package tp03.selenium;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.time.Duration;
import java.util.List;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.edge.EdgeDriver;
import org.openqa.selenium.edge.EdgeOptions;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

class ConnexionTest {
    private static final String SITE = "https://the-internet.herokuapp.com";
    private static final String URL_CONNEXION = SITE + "/login";
    private static final String URL_SECURISEE = SITE + "/secure";
    private static final String IDENTIFIANT = "tomsmith";
    private static final String MOT_DE_PASSE = "SuperSecretPassword!";

    private WebDriver navigateur;
    private WebDriverWait attente;
    private LoginPage connexion;

    @BeforeEach
    void ouvrirNavigateur() {
        String choix = System.getProperty("selenium.browser", "chrome");
        List<String> options = List.of("--headless=new", "--window-size=1280,800");
        navigateur = switch (choix) {
            case "chrome" -> new ChromeDriver(new ChromeOptions().addArguments(options));
            case "edge" -> new EdgeDriver(new EdgeOptions().addArguments(options));
            default -> throw new IllegalArgumentException(
                    "Navigateur inconnu : " + choix + ". Valeurs possibles : chrome, edge.");
        };
        navigateur.manage().timeouts().pageLoadTimeout(Duration.ofSeconds(30));
        attente = new WebDriverWait(navigateur, Duration.ofSeconds(10));
        connexion = new LoginPage(navigateur, attente);
        connexion.ouvrir(URL_CONNEXION);
    }

    @AfterEach
    void fermerNavigateur() {
        if (navigateur != null) {
            navigateur.quit();
        }
    }

    @Test
    void connexionValide() {
        PageSecurisee page = connexion.seConnecter(IDENTIFIANT, MOT_DE_PASSE);

        attente.until(ExpectedConditions.urlToBe(URL_SECURISEE));
        assertEquals("You logged into a secure area!", page.message());
        assertEquals(URL_SECURISEE, navigateur.getCurrentUrl());
        System.out.println("Q2 - Connexion valide : message et URL /secure verifies.");
    }

    @Test
    void motDePasseErrone() {
        connexion.soumettre(IDENTIFIANT, "incorrect");

        attente.until(ExpectedConditions.urlToBe(URL_CONNEXION));
        assertEquals("Your password is invalid!", connexion.message());
        assertEquals(URL_CONNEXION, navigateur.getCurrentUrl());
        System.out.println("Q3 - Mot de passe errone : erreur et URL /login verifiees.");
    }

    @Test
    void deconnexion() {
        PageSecurisee page = connexion.seConnecter(IDENTIFIANT, MOT_DE_PASSE);
        attente.until(ExpectedConditions.urlToBe(URL_SECURISEE));
        LoginPage retour = page.seDeconnecter();

        attente.until(ExpectedConditions.urlToBe(URL_CONNEXION));
        assertEquals("You logged out of the secure area!", retour.message());
        assertEquals(URL_CONNEXION, navigateur.getCurrentUrl());
        System.out.println("Q4 - Deconnexion : message et retour a /login verifies.");
    }
}
