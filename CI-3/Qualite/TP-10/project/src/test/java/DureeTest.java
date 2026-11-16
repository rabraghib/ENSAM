import static org.junit.jupiter.api.Assertions.assertAll;
import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertEquals;

import java.util.stream.Stream;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.RepeatedTest;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.Arguments;
import org.junit.jupiter.params.provider.CsvFileSource;
import org.junit.jupiter.params.provider.CsvSource;
import org.junit.jupiter.params.provider.MethodSource;
import org.junit.jupiter.params.provider.ValueSource;

/**
 * TP 10 : tests de la classe Duree fournie avec le cours.
 * Contrat : format hh:mm:ss ; comparaison -1, 0 ou 1 ; egalite par composantes.
 */
class DureeTest {

    // Q1 : les 60 valeurs valides, et pas seulement les bornes.
    @DisplayName("Q1 - ValueSource : 60 secondes valides")
    @ParameterizedTest(name = "Q1 [{index}] secondes={0}")
    @ValueSource(ints = {
        0, 1, 2, 3, 4, 5, 6, 7, 8, 9,
        10, 11, 12, 13, 14, 15, 16, 17, 18, 19,
        20, 21, 22, 23, 24, 25, 26, 27, 28, 29,
        30, 31, 32, 33, 34, 35, 36, 37, 38, 39,
        40, 41, 42, 43, 44, 45, 46, 47, 48, 49,
        50, 51, 52, 53, 54, 55, 56, 57, 58, 59
    })
    void q1_setSecondes_accepteToutesLesValeursValides(int secondes) {
        Duree duree = new Duree(0, 0, 0);
        assertDoesNotThrow(() -> duree.setSecondes(secondes));
        assertEquals(secondes, duree.getSecondes());
    }

    // Q2 : chaines attendues definies par le contrat de formatDuree.
    @DisplayName("Q2 - CsvSource : 8 formats attendus")
    @ParameterizedTest(name = "Q2 [{index}] {0}h {1}m {2}s -> {3}")
    @CsvSource({
        "0, 0, 0, 00:00:00",
        "0, 0, 1, 00:00:01",
        "0, 1, 0, 00:01:00",
        "1, 0, 0, 01:00:00",
        "1, 2, 3, 01:02:03",
        "9, 9, 9, 09:09:09",
        "12, 34, 56, 12:34:56",
        "23, 59, 59, 23:59:59"
    })
    void q2_formatDuree_retourneLeFormatAttendu(
            int heures, int minutes, int secondes, String attendu) {
        Duree duree = new Duree(heures, minutes, secondes);
        assertEquals(attendu, duree.formatDuree());
    }

    // Q3 : le CSV est une ressource du classpath, pas un chemin absolu Windows.
    @DisplayName("Q3 - CsvFileSource : 9 comparaisons")
    @ParameterizedTest(name = "Q3 [{index}] ({0},{1},{2}) vs ({3},{4},{5}) -> {6}")
    @CsvFileSource(resources = "/duree_comparer_tests.csv", numLinesToSkip = 1)
    void q3_comparer_litLesCasDuCsv(
            int h1, int m1, int s1, int h2, int m2, int s2, int attendu) {
        Duree premiere = new Duree(h1, m1, s1);
        Duree seconde = new Duree(h2, m2, s2);
        assertEquals(attendu, premiere.comparer(seconde));
    }

    // Q4 : objets construits a l'execution par une methode source statique.
    @DisplayName("Q4 - MethodSource : 7 cas d'egalite")
    @ParameterizedTest(name = "Q4 [{index}] {3}")
    @MethodSource("casEgalite")
    void q4_isEquals_verifieLesObjets(
            Duree premiere, Duree seconde, boolean attendu, String cas) {
        assertAll(cas,
            () -> assertEquals(attendu, premiere.isEquals(seconde)),
            () -> assertEquals(attendu, seconde.isEquals(premiere))
        );
    }

    static Stream<Arguments> casEgalite() {
        Duree memeInstance = new Duree(1, 2, 3);
        return Stream.of(
            Arguments.of(new Duree(0, 0, 0), new Duree(0, 0, 0), true, "durees nulles"),
            Arguments.of(new Duree(1, 2, 3), new Duree(1, 2, 3), true, "objets distincts egaux"),
            Arguments.of(new Duree(23, 59, 59), new Duree(23, 59, 59), true, "valeurs hautes"),
            Arguments.of(new Duree(1, 2, 3), new Duree(2, 2, 3), false, "heures differentes"),
            Arguments.of(new Duree(1, 2, 3), new Duree(1, 3, 3), false, "minutes differentes"),
            Arguments.of(new Duree(1, 2, 3), new Duree(1, 2, 4), false, "secondes differentes"),
            Arguments.of(memeInstance, memeInstance, true, "meme instance")
        );
    }

    // Q5 : comparer est critique pour ordonner correctement les durees.
    @DisplayName("Q5 - RepeatedTest : 5 repetitions de comparer")
    @RepeatedTest(value = 5, name = "Q5 comparer : repetition {currentRepetition}/{totalRepetitions}")
    void q5_comparer_resteCoherent() {
        Duree courte = new Duree(0, 59, 59);
        Duree longue = new Duree(1, 0, 0);
        Duree egale = new Duree(1, 0, 0);
        assertAll(
            () -> assertEquals(-1, courte.comparer(longue)),
            () -> assertEquals(1, longue.comparer(courte)),
            () -> assertEquals(0, longue.comparer(egale))
        );
    }
}
