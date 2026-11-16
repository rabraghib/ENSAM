package test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.times;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import java.util.Arrays;
import java.util.List;

import main.CalculatriceAire;
import main.Cercle;
import main.IForme;
import main.Rectangle;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

@DisplayName("Exercice 1 - Calcul des aires")
class CalculatriceAireTest {
    @Test
    @DisplayName("1) Cercle et rectangle : aire totale 20,56 a 0,01 pres")
    void aire_additionneLesFormesConcretes() {
        List<IForme> formes = Arrays.asList(new Cercle(2.0), new Rectangle(2, 4));

        assertEquals(20.56, CalculatriceAire.aire(formes), 0.01);
    }

    @Test
    @DisplayName("2 a/b/c) Carre simule : aire 4, total 24,56 et un appel")
    void aire_utiliseLeCarreSimuleUneSeuleFois() {
        IForme carre = mock(IForme.class);
        when(carre.aire()).thenReturn(4.0);
        List<IForme> formes = Arrays.asList(new Cercle(2.0), new Rectangle(2, 4), carre);

        assertEquals(24.56, CalculatriceAire.aire(formes), 0.01);
        verify(carre, times(1)).aire();
    }
}
