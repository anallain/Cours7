import React, { useContext } from "react";
import { Link } from "react-router-dom";
import { AuthContext } from "../context/AuthContext";
import { TestComponent } from "./TestComponent";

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
            {isAuthenticated && <a href="/dashboard">Tableau de bord</a>}
            {/* Lien visible UNIQUEMENT par les administrateurs */}
            {/* {user && user.role === "admin" && (
                <Link to="/admin">Panel Admin</Link>
            )} */}
            {user && user.role === "admin" && <a href="/admin">Panel Admin</a>}
            <TestComponent></TestComponent>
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
