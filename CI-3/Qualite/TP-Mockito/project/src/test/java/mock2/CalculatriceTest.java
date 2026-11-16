package mock2;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.times;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

@DisplayName("Exercice 2 - Addition")
class CalculatriceTest {
    @Test
    @DisplayName("1) Iaddition simulee : 10 + 20 = 30")
    void calCSomme_utiliseLeServiceSimule() {
        Iaddition service = mock(Iaddition.class);
        when(service.add(10, 20)).thenReturn(30);
        Calculatrice calculatrice = new Calculatrice(service);

        assertEquals(30, calculatrice.calCSomme(10, 20));
        verify(service, times(1)).add(10, 20);
    }

    @Test
    @DisplayName("2) Additionneur concret : 10 + 20 = 30")
    void calCSomme_utiliseAdditionneurConcret() {
        Iaddition service = new additionneur();
        Calculatrice calculatrice = new Calculatrice(service);

        assertEquals(30, calculatrice.calCSomme(10, 20));
    }
}
