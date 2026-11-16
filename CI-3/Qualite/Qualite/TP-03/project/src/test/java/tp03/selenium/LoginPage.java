package tp03.selenium;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.WebElement;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

final class LoginPage {
    private static final By IDENTIFIANT = By.id("username");
    private static final By MOT_DE_PASSE = By.id("password");
    private static final By CONNEXION = By.cssSelector("#login button[type='submit']");
    private static final By MESSAGE = By.id("flash");

    private final WebDriver navigateur;
    private final WebDriverWait attente;

    LoginPage(WebDriver navigateur, WebDriverWait attente) {
        this.navigateur = navigateur;
        this.attente = attente;
    }

    void ouvrir(String url) {
        navigateur.get(url);
    }

    PageSecurisee seConnecter(String identifiant, String motDePasse) {
        soumettre(identifiant, motDePasse);
        return new PageSecurisee(navigateur, attente);
    }

    void soumettre(String identifiant, String motDePasse) {
        attente.until(ExpectedConditions.visibilityOfElementLocated(IDENTIFIANT)).sendKeys(identifiant);
        attente.until(ExpectedConditions.visibilityOfElementLocated(MOT_DE_PASSE)).sendKeys(motDePasse);
        attente.until(ExpectedConditions.elementToBeClickable(CONNEXION)).click();
    }

    String message() {
        return lireMessage(attente);
    }

    static String lireMessage(WebDriverWait attente) {
        WebElement bandeau = attente.until(ExpectedConditions.visibilityOfElementLocated(MESSAGE));
        // Le texte visible comprend aussi le symbole du bouton de fermeture.
        return bandeau.getText().replaceFirst("\\s*×\\s*$", "").strip();
    }
}
