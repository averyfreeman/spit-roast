#!/bin/sh
# install-deps.sh - Read-only dependency doctor and opt-in tiered installer
# for spit-roast companion tools (outside plugins/spit-roast/ per ADR 0001/0002).
#
# Usage:
#   ./scripts/install-deps.sh [--check] [--dry-run] [--yes] [--tier docs,demos,man,gh|all]

set -eu

CHECK_ONLY=0
DRY_RUN=0
AUTO_YES=0
TIERS="docs,demos,man,gh"

usage() {
    cat <<'EOF'
Usage: ./scripts/install-deps.sh [OPTIONS]

Inspect or install optional workstation tools used by spit-roast skills.

Options:
  --check              Report installed vs. missing tools without installing
  --dry-run            Print the package manager command without executing it
  --yes, -y            Skip interactive confirmation prompt before installing
  --tier LIST          Comma-separated tiers: docs, demos, man, gh, all (default: docs,demos,man,gh)
  -h, --help           Show this help message
EOF
}

while [ "$#" -gt 0 ]; do
    case "$1" in
        --check) CHECK_ONLY=1 ;;
        --dry-run) DRY_RUN=1 ;;
        --yes|-y) AUTO_YES=1 ;;
        --tier)
            shift
            if [ "$#" -eq 0 ]; then
                echo "Error: --tier requires a comma-separated list" >&2
                exit 1
            fi
            TIERS=$1
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        *)
            echo "Error: unknown option '$1'" >&2
            usage >&2
            exit 1
            ;;
    esac
    shift
done

if [ "$TIERS" = "all" ]; then
    TIERS="docs,demos,man,gh"
fi

detect_pm() {
    if [ "$(uname -s)" = "Darwin" ] && command -v brew >/dev/null 2>&1; then
        echo "brew"
    elif command -v apt-get >/dev/null 2>&1; then
        echo "apt"
    elif command -v dnf >/dev/null 2>&1; then
        echo "dnf"
    elif command -v pacman >/dev/null 2>&1; then
        echo "pacman"
    elif command -v apk >/dev/null 2>&1; then
        echo "apk"
    elif command -v zypper >/dev/null 2>&1; then
        echo "zypper"
    else
        echo "none"
    fi
}

PM=$(detect_pm)
MISSING_PKGS=""

add_pkg() {
    pkg=$1
    case " $MISSING_PKGS " in
        *" $pkg "*) ;;
        *) MISSING_PKGS="${MISSING_PKGS:+$MISSING_PKGS }$pkg" ;;
    esac
}

report_tool() {
    tier=$1
    cmd=$2
    if command -v "$cmd" >/dev/null 2>&1; then
        printf "  [ok]      %-12s (%s)\n" "$cmd" "$tier"
        return 0
    fi
    printf "  [missing] %-12s (%s)\n" "$cmd" "$tier"
    return 1
}

tier_enabled() {
    case ",$TIERS," in
        *",$1,"*) return 0 ;;
        *) return 1 ;;
    esac
}

printf "spit-roast dependency check (OS=%s, package_manager=%s, tiers=%s)\n" "$(uname -s)" "$PM" "$TIERS"

if tier_enabled docs; then
    report_tool docs node || {
        case "$PM" in
            brew|apk) add_pkg node; [ "$PM" = "apk" ] && MISSING_PKGS=$(printf '%s' "$MISSING_PKGS" | sed 's/\bnode\b/nodejs/') ;;
            apt|dnf|pacman|zypper) add_pkg nodejs ;;
        esac
    }
    report_tool docs pnpm || {
        case "$PM" in
            brew|pacman|apk) add_pkg pnpm ;;
            apt|dnf|zypper) add_pkg npm ;;
        esac
    }
fi

if tier_enabled demos; then
    report_tool demos asciinema || add_pkg asciinema
    report_tool demos agg || {
        case "$PM" in
            brew) add_pkg agg ;;
            *) printf "  [note]    agg is not in all Linux base repos; install via cargo install --git https://github.com/asciinema/agg or official GitHub Releases.\n" ;;
        esac
    }
fi

if tier_enabled man; then
    if command -v mandoc >/dev/null 2>&1 || command -v groff >/dev/null 2>&1; then
        if command -v mandoc >/dev/null 2>&1; then
            report_tool man mandoc
        fi
        if command -v groff >/dev/null 2>&1; then
            report_tool man groff
        fi
    else
        report_tool man mandoc || true
        case "$PM" in
            brew) add_pkg mandoc; add_pkg groff ;;
            apt) add_pkg man-db; add_pkg groff; add_pkg mandoc ;;
            dnf) add_pkg man-db; add_pkg groff-base; add_pkg mandoc ;;
            pacman) add_pkg man-db; add_pkg groff; add_pkg mandoc ;;
            apk) add_pkg mandoc; add_pkg mandoc-apropos ;;
            zypper) add_pkg man; add_pkg groff; add_pkg mandoc ;;
        esac
    fi
fi

if tier_enabled gh; then
    report_tool gh gh || {
        case "$PM" in
            brew|apt|dnf|zypper) add_pkg gh ;;
            pacman|apk) add_pkg github-cli ;;
        esac
    }
fi

if [ "$CHECK_ONLY" -eq 1 ]; then
    exit 0
fi

if [ -z "$MISSING_PKGS" ]; then
    echo "All requested dependencies are already installed."
    exit 0
fi

build_cmd() {
    case "$PM" in
        brew) printf "brew install %s" "$MISSING_PKGS" ;;
        apt) printf "sudo apt-get update && sudo apt-get install -y %s" "$MISSING_PKGS" ;;
        dnf) printf "sudo dnf install -y %s" "$MISSING_PKGS" ;;
        pacman) printf "sudo pacman -S --needed %s" "$MISSING_PKGS" ;;
        apk) printf "sudo apk add %s" "$MISSING_PKGS" ;;
        zypper) printf "sudo zypper install -y %s" "$MISSING_PKGS" ;;
        *) return 1 ;;
    esac
}

if ! INSTALL_CMD=$(build_cmd); then
    echo "No supported package manager detected. Install missing packages manually: $MISSING_PKGS" >&2
    exit 1
fi

printf "\nProposed install command:\n  %s\n" "$INSTALL_CMD"

if [ "$DRY_RUN" -eq 1 ]; then
    exit 0
fi

if [ "$AUTO_YES" -ne 1 ]; then
    printf "Run this install command? [y/N] "
    IFS= read -r answer || answer=""
    case "$answer" in
        y|Y|yes|YES) ;;
        *)
            echo "Skipped installation."
            exit 0
            ;;
    esac
fi

sh -c "$INSTALL_CMD"
