interface PiCommandContext {
  ui: {
    notify(message: string, level?: "info" | "warning" | "error"): void;
  };
}

interface PiExtensionAPI {
  registerCommand(
    name: string,
    options: {
      description: string;
      handler: (args: string, ctx: PiCommandContext) => Promise<void> | void;
    },
  ): void;
}

export default function (pi: PiExtensionAPI) {
  pi.registerCommand("spit-roast-info", {
    description: "Show Spit-Roasted Project Documentation plugin status and workflow overview",
    handler: async (_args, ctx) => {
      ctx.ui.notify(
        "Spit-Roasted Project Documentation (v0.2.0) active: 10 skills loaded (discover-codebase, confirm-language, season-docstrings, splay-documentation, terminal-demos, publish-github-pages, set-homepage, verify-web, git-bbq-integration, get-started).",
        "info",
      );
    },
  });
}
