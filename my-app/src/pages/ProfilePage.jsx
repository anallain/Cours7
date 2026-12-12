import React, { useState, useEffect } from "react";
import axiosInstance from "../api/axiosInstance"; // On importe NOTRE instance !

const ProfilePage = () => {
    const [profile, setProfile] = useState(null);
    const [error, setError] = useState("");

    useEffect(() => {
        const fetchProfile = async () => {
            try {
                // L'appel API est maintenant incroyablement simple.
                // Toute la logique de token est cachée dans axiosInstance.
                const response = await axiosInstance.get("/profile/me/"); // Endpoint protégé
                setProfile(response.data);
            } catch (err) {
                console.error("Erreur lors de la récupération du profil", err);
                setError("Impossible de charger le profil.");
            }
        };

        fetchProfile();
    }, []);

    if (error) return <p>{error}</p>;
    if (!profile) return <p>Chargement...</p>;

    return (
        <div>
            <h1>Profil de {profile.email}</h1>
            <p>
                Numéro de téléphone : {profile.phone_number || "Non renseigné"}
            </p>
        </div>
    );
};

export default ProfilePage;
