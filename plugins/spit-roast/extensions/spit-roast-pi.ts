/**
 * Subset of the Pi Coder command execution context used by the Spit-Roast shim.
 */
interface PiCommandContext {
  /** User-interface notification helpers exposed by the Pi Coder host. */
  ui: {
    /**
     * Display a transient notification banner in the Pi Coder UI.
     *
     * @param message - Human-readable status text shown to the user.
     * @param level - Optional severity styling for the notification banner.
     */
    notify(message: string, level?: "info" | "warning" | "error"): void;
  };
}

/**
 * Subset of the Pi Coder extension API required to register slash commands.
 */
interface PiExtensionAPI {
  /**
   * Register a user-invocable slash command with the Pi Coder host.
   *
   * @param name - Command identifier exposed without a leading slash.
   * @param options - Command description and invocation handler.
   */
  registerCommand(
    name: string,
    options: {
      /** Short summary displayed in Pi Coder command listings. */
      description: string;
      /**
       * Execute the registered slash command.
       *
       * @param args - Raw argument string supplied after the command name.
       * @param ctx - Host command context providing UI notification methods.
       */
      handler: (args: string, ctx: PiCommandContext) => Promise<void> | void;
    },
  ): void;
}

/**
 * Register the Spit-Roasted Project Documentation status shim with Pi Coder.
 *
 * Exposes `/spit-roast-info` so users can confirm the installed plugin version
 * and active skill count without invoking an LLM workflow.
 *
 * @param pi - Pi Coder extension API provided when the local package loads.
 */
export default function (pi: PiExtensionAPI) {
  pi.registerCommand("spit-roast-info", {
    description: "Show Spit-Roasted Project Documentation plugin status and workflow overview",
    handler: async (_args, ctx) => {
      ctx.ui.notify(
        "Spit-Roasted Project Documentation (v0.7.0) active: 5 skills loaded (spit-roast, add-docstrings, build-docs, build-man, record-demos) with dynamic language profiles, ecosystem-gated manpage resources, terminal-app CommandDemo layouts, and gated workflow stages.",
        "info",
      );
    },
  });
}
