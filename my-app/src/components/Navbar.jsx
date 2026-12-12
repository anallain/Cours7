import React, { useContext } from "react";
import { Link } from "react-router-dom";
import { AuthContext } from "../context/AuthContext";

const Navbar = () => {
    const { isAuthenticated, user, logout } = useContext(AuthContext);

    return (
        <nav
            style={{
                display: "flex",
                gap: "1rem",
                padding: "1rem",
                background: "#eee",
            }}
        >
            {/* <Link to="/">Accueil</Link> */}
            <a href="/">Accueil</a>{" "}
            {/* Pour une raison inconnu, les Link ne fonctionnent pas */}
            {/* Lien visible par tous les utilisateurs connectés */}
            {/* {isAuthenticated && <Link to="/dashboard">Tableau de bord</Link>} */}
            {/* Lien visible UNIQUEMENT par les administrateurs */}
            {/* {user && user.role === "admin" && (
                <Link to="/admin">Panel Admin</Link>
            )} */}
            <div style={{ marginLeft: "auto" }}>
                {isAuthenticated ? (
                    <>
                        <span>Bonjour, {user?.username}</span>
                        <button onClick={logout} style={{ marginLeft: "1rem" }}>
                            Déconnexion
                        </button>
                    </>
                ) : (
                    <div>
                        <a href="/login">Connexion</a>
                    </div>
                )}
            </div>
        </nav>
    );
};

export default Navbar;
