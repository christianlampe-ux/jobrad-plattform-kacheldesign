import {
	gearsModuleFederation,
	gearsPlugin,
} from "@jobrad-gmbh/gears-plugin-rsbuild";
import { defineConfig } from "@rsbuild/core";
import { getOAuthToken } from "@jobrad-gmbh/gears-auth";

const registryUrl = process.env.GEARS_REGISTRY_URL ?? "https://gears.jobrad.dev";

// Statischer Prototyp: index.html (aus tools/build.py) und Dateien werden unverändert kopiert.
// output.copy statt public/, weil nur Build-Ausgaben nach Gears hochgeladen werden.
export default defineConfig({
	plugins: [
		gearsModuleFederation({ name: "kacheldesign" }),
		// Gears lässt nur den persönlichen Namespace zu (siehe HANDOFF.md, Abschnitt 12).
		gearsPlugin({
			registryUrl,
			token: getOAuthToken,
			repository: "christian.lampe/jobrad-plattform-kacheldesign",
			failOnError: true,
		}),
	],
	source: { entry: { gears_stub: "./scripts/gears-stub.js" } },
	tools: { htmlPlugin: false },
	output: {
		cleanDistPath: true,
		copy: [
			{ from: "index.html" },
			{ from: "support.js" },
			{ from: "image-slot.js" },
			{ from: "manifest.webmanifest" },
			{ from: ".image-slots.state.json" }, // Fotos der Bild-Slots (z. B. Startseite)
			{ from: "vendor", to: "vendor" },
			{ from: "assets", to: "assets" },
			{ from: "mockups", to: "mockups" }, // Prozess-Grafiken und Mockups (z. B. mockups/prozess/H-standalone.html)
		],
	},
});
