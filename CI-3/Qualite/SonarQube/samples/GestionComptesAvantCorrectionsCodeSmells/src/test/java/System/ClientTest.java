package system;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;
import org.junit.jupiter.api.Test;

class ClientTest {
    @Test
    void constructeurVideEtAccesseurs() {
        try (Client client = new Client()) {
            client.setNomClient("RAGHIB");
            client.setPrenomClient("Rabya");
            client.setNumClient(11);
            List<Compte> comptes = new ArrayList<>();
            comptes.add(new Compte(null, 1, 100));
            client.setMCompte(comptes);
            assertEquals("RAGHIB", client.getNomClient());
            assertEquals("Rabya", client.getPrenomClient());
            assertEquals(11, client.getNumClient());
            assertSame(comptes, client.getMCompte());
            assertEquals(1, client.getMCompte().size());
        }
    }

    @Test
    void journalEcritEtHandlerReinitialisable() throws IOException {
        String marqueur = "client-" + UUID.randomUUID();
        try (Client client = new Client(marqueur, 42, "test-journal")) {
            client.initialiseFileHandler();
            client.initialiseFileHandler();
            client.getMCompte().add(new Compte(null, 7, 250));
            client.afficherClient();
        }
        String journal = Files.readString(Path.of("app.log"));
        assertTrue(journal.contains(marqueur));
        assertTrue(journal.contains("NumCompte=7, Solde=250.0"));
    }

    @Test
    void clientSansCompteJournalise() throws IOException {
        String marqueur = "sans-compte-" + UUID.randomUUID();
        try (Client client = new Client(marqueur, 9, "vide")) {
            client.initialiseFileHandler();
            client.afficherClient();
            assertTrue(client.getMCompte().isEmpty());
        }
        assertTrue(Files.readString(Path.of("app.log")).contains(marqueur));
    }
}
