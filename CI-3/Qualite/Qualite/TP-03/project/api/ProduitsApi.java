import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.Executors;
import java.util.concurrent.ThreadLocalRandom;

public class ProduitsApi {
    private static final int PORT = 8080;
    private static final int FILS = 10;
    private static final int DELAI_MIN_MS = 20;
    private static final int DELAI_MAX_MS = 80;
    private static final String ROUTE = "/api/produits";
    private static final byte[] PRODUITS = """
            [{"id":1,"nom":"Clavier"},{"id":2,"nom":"Souris"}]
            """.getBytes(StandardCharsets.UTF_8);

    public static void main(String[] args) throws IOException {
        HttpServer serveur = HttpServer.create(new InetSocketAddress("localhost", PORT), 256);
        serveur.setExecutor(Executors.newFixedThreadPool(FILS));
        serveur.createContext(ROUTE, ProduitsApi::servirProduits);
        serveur.start();
        System.out.println("API en écoute sur http://localhost:" + PORT + ROUTE);
    }

    private static void servirProduits(HttpExchange requete) throws IOException {
        try (requete) {
            if (!ROUTE.equals(requete.getRequestURI().getPath())) {
                requete.sendResponseHeaders(404, -1);
                return;
            }
            if (!"GET".equals(requete.getRequestMethod())) {
                requete.getResponseHeaders().set("Allow", "GET");
                requete.sendResponseHeaders(405, -1);
                return;
            }
            try {
                Thread.sleep(ThreadLocalRandom.current().nextInt(DELAI_MIN_MS, DELAI_MAX_MS + 1));
            } catch (InterruptedException exception) {
                Thread.currentThread().interrupt();
                requete.sendResponseHeaders(503, -1);
                return;
            }
            requete.getResponseHeaders().set("Content-Type", "application/json; charset=utf-8");
            requete.sendResponseHeaders(200, PRODUITS.length);
            requete.getResponseBody().write(PRODUITS);
        }
    }
}
