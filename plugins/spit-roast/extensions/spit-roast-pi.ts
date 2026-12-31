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
        "Spit-Roasted Project Documentation (v0.4.0) active: 4 skills loaded (spit-roast, add-docstrings, build-docs, record-demos) with dynamic language profiles and gated workflow stages.",
        "info",
      );
    },
  });
}
