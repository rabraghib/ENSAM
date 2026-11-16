package system;

import static org.junit.jupiter.api.Assertions.assertEquals;
import java.io.IOException;
import java.time.LocalDate;
import org.junit.jupiter.api.Test;

class CompteTest {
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
}
