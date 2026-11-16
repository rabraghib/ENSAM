package tp03.selenium;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

final class PageSecurisee {
    private static final By DECONNEXION = By.cssSelector("a[href='/logout']");

    private final WebDriver navigateur;
    private final WebDriverWait attente;

    PageSecurisee(WebDriver navigateur, WebDriverWait attente) {
        this.navigateur = navigateur;
        this.attente = attente;
    }

    String message() {
        return LoginPage.lireMessage(attente);
    }

    LoginPage seDeconnecter() {
        attente.until(ExpectedConditions.elementToBeClickable(DECONNEXION)).click();
        return new LoginPage(navigateur, attente);
    }
}
