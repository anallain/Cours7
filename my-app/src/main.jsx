// Fichier: src/main.jsx
import * as Sentry from "@sentry/react";
import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App.jsx";
import "./index.css";

// On configure Sentry UNIQUEMENT en production
// On utilise la variable `import.meta.env.PROD`, fournie automatiquement par Vite
//if (import.meta.env.PROD) {
/* Sentry.init({
    //dsn: import.meta.env.VITE_SENTRY_DSN, // On la charge depuis les variables d'env
    dsn: "https://820105f021f9df4541723e95aa042f87@o4512590914125824.ingest.de.sentry.io/4512596472954960",

    integrations: [
        // Cette intégration active le monitoring de performance.
        // Elle permet de voir, par exemple, combien de temps prennent les appels API.
        Sentry.browserTracingIntegration(),

        // Cette intégration enregistre les sessions utilisateur où une erreur se produit.
        // C'est comme avoir une "vidéo" de ce que l'utilisateur a fait avant le bug.
        Sentry.replayIntegration(),
    ],

    // On configure le taux d'échantillonnage pour la performance.
    // 1.0 signifie qu'on capture 100% des transactions pour analyse.
    //traces_sample_rate: 1.0,
    tracesSampleRate: 1.0,

    // On configure le taux d'échantillonnage pour les "replays" de session.
    replaysSessionSampleRate: 0.1,
    // replays_session_sample_rate: 0.1, // On enregistre 10% des sessions.
    //replays_on_error_sample_rate: 1.0, // Mais on enregistre 100% des sessions où une erreur survient.
    replaysOnErrorSampleRate: 1.0,
});
//} */

ReactDOM.createRoot(document.getElementById("root")).render(
    <React.StrictMode>
        <App />
    </React.StrictMode>,
);
