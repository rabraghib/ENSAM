package system;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import java.io.IOException;
import java.time.LocalDate;
import org.junit.jupiter.api.Test;

class CompteTest {
    private static final float DELTA = 0.001f;
    @Test
    void scenarioDuSujet() throws IOException {
        Compte premier = new Compte(LocalDate.of(2017, 10, 10), 1, 1000);
        Compte second = new Compte(LocalDate.of(2017, 11, 11), 2, 2000);
        try (Client client = new Client("ensam", 11, "ensam")) {
            client.initialiseFileHandler();
            client.getMCompte().add(premier);
            client.getMCompte().add(second);
            client.afficherClient();
            premier.crediter(500);
            premier.virement(second, 1000);
            client.afficherClient();
            assertEquals(500, premier.getSolde());
            assertEquals(3000, second.getSolde());
        }
    }

    @Test
    void constructeurEtDescription() {
        LocalDate date = LocalDate.of(2026, 11, 2);
        Compte compte = new Compte(date, 7, 120);
        assertEquals(date, compte.getDateCreation());
        assertEquals(7, compte.getNumCompte());
        assertEquals(120, compte.getSolde(), DELTA);
        assertEquals("Compte cree le 2026-11-02, NumCompte=7, Solde=120.0", compte.toString());
    }

    @Test
    void constructeurVideEtAccesseurs() {
        Compte compte = new Compte();
        LocalDate date = LocalDate.of(2025, 1, 31);
        compte.setDateCreation(date);
        compte.setNumCompte(12);
        assertEquals(date, compte.getDateCreation());
        assertEquals(12, compte.getNumCompte());
        assertEquals(0, compte.getSolde(), DELTA);
    }

    @Test
    void soldeNegatifRefuseEtZeroAccepte() {
        Compte compte = new Compte();
        compte.setSolde(100);
        compte.setSolde(-1);
        assertEquals(100, compte.getSolde(), DELTA);
        compte.setSolde(0);
        assertEquals(0, compte.getSolde(), DELTA);
    }

    @Test
    void debitPartielTotalEtNul() {
        Compte compte = new Compte(null, 1, 100);
        compte.debiter(40);
        assertEquals(60, compte.getSolde(), DELTA);
        compte.debiter(0);
        assertEquals(60, compte.getSolde(), DELTA);
        compte.debiter(60);
        assertEquals(0, compte.getSolde(), DELTA);
    }

    @Test
    void debitInsuffisantOuNegatifSansModification() {
        Compte compte = new Compte(null, 1, 100);
        compte.debiter(101);
        assertEquals(100, compte.getSolde(), DELTA);
        compte.debiter(-10);
        assertEquals(100, compte.getSolde(), DELTA);
    }

    @Test
    void creditPositifNulEtNegatif() {
        Compte compte = new Compte(null, 1, 100);
        compte.crediter(25);
        assertEquals(125, compte.getSolde(), DELTA);
        compte.crediter(0);
        assertEquals(125, compte.getSolde(), DELTA);
        compte.crediter(-25);
        assertEquals(125, compte.getSolde(), DELTA);
    }

    @Test
    void virementRefuseSansCreationDArgent() {
        Compte source = new Compte(null, 1, 100);
        Compte destination = new Compte(null, 2, 200);
        source.virement(destination, 101);
        assertEquals(100, source.getSolde(), DELTA);
        assertEquals(200, destination.getSolde(), DELTA);
        source.virement(destination, -10);
        assertEquals(100, source.getSolde(), DELTA);
        assertEquals(200, destination.getSolde(), DELTA);
    }

    @Test
    void virementTotalNulEtVersSoiMeme() {
        Compte source = new Compte(null, 1, 100);
        Compte destination = new Compte(null, 2, 200);
        source.virement(source, 30);
        assertEquals(100, source.getSolde(), DELTA);
        source.virement(destination, 0);
        assertEquals(100, source.getSolde(), DELTA);
        assertEquals(200, destination.getSolde(), DELTA);
        source.virement(destination, 100);
        assertEquals(0, source.getSolde(), DELTA);
        assertEquals(300, destination.getSolde(), DELTA);
    }

    @Test
    void destinataireAbsentRefuseAvantDebit() {
        Compte source = new Compte(null, 1, 100);
        assertThrows(NullPointerException.class, () -> source.virement(null, 50));
        assertEquals(100, source.getSolde(), DELTA);
    }
}
