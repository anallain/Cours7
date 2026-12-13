// Fichier: src/main.jsx
import * as Sentry from "@sentry/react";
import { useState } from "react";
import "./App.css";
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import HomePage from "./pages/HomePage";
import LoginPage from "./pages/LoginPage";
import DashboardPage from "./pages/DashboardPage";
import ProfilePage from "./pages/ProfilePage";
import SettingsPage from "./pages/SettingsPage";
import ProtectedRoute from "./components/ProtectedRoute";
import { AuthProvider } from "./context/AuthContext";
import Navbar from "./components/Navbar";
import AdminRoute from "./components/AdminRoute";
import AdminPanel from "./pages/AdminPanel";
import UserListPage from "./pages/UserListPage";

Sentry.init({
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

export default function App() {
    return (
        <Sentry.ErrorBoundary>
            <AuthProvider>
                <Navbar />
                <Router>
                    <Routes>
                        {/* Routes Publiques */}
                        <Route path="/" element={<HomePage />} />
                        <Route path="/login" element={<LoginPage />} />

                        {/* Routes Protégées */}
                        <Route
                            path="/dashboard"
                            element={
                                <ProtectedRoute>
                                    <DashboardPage />
                                </ProtectedRoute>
                            }
                        />
                        <Route
                            path="/profile"
                            element={
                                <ProtectedRoute>
                                    <ProfilePage />
                                </ProtectedRoute>
                            }
                        />
                        <Route
                            path="/settings"
                            element={
                                <ProtectedRoute>
                                    <SettingsPage />
                                </ProtectedRoute>
                            }
                        />
                        <Route
                            path="/admin"
                            element={
                                <AdminRoute>
                                    <AdminPanel />
                                    <UserListPage />
                                </AdminRoute>
                            }
                        />
                    </Routes>
                </Router>
            </AuthProvider>
        </Sentry.ErrorBoundary>
    );
}
