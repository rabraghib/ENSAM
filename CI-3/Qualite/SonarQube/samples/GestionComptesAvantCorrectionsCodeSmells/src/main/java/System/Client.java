package system;

import java.io.IOException;
import java.util.ArrayList;
import java.util.List;
import java.util.logging.FileHandler;
import java.util.logging.Level;
import java.util.logging.Logger;
import java.util.logging.SimpleFormatter;

public class Client implements AutoCloseable {
    private static final Logger LOGGER = Logger.getLogger(Client.class.getName());
    private String nomClient;
    private int numClient;
    private String prenomClient;
    private List<Compte> mCompte = new ArrayList<>();
    private FileHandler fileHandler;

    public Client() {
        // Les attributs seront renseignes par les setters.
    }

    public Client(String nomClient, int numClient, String prenomClient) {
        this.nomClient = nomClient;
        this.numClient = numClient;
        this.prenomClient = prenomClient;
    }

    public void initialiseFileHandler() throws IOException {
        close();
        fileHandler = new FileHandler("app.log", true);
        fileHandler.setFormatter(new SimpleFormatter());
        LOGGER.setUseParentHandlers(false);
        LOGGER.addHandler(fileHandler);
    }

    public void afficherClient() {
        LOGGER.log(Level.INFO, "Nom du client : {0}", nomClient);
        LOGGER.log(Level.INFO, "Numero du client : {0}", numClient);
        LOGGER.log(Level.INFO, "Prenom du client : {0}", prenomClient);
        LOGGER.info("Les comptes bancaires associes :");
        for (Compte compte : mCompte) {
            LOGGER.log(Level.INFO, "{0}", compte);
        }
    }

    public String getNomClient() { return nomClient; }
    public int getNumClient() { return numClient; }
    public String getPrenomClient() { return prenomClient; }
    public List<Compte> getMCompte() { return mCompte; }
    public void setNomClient(String nomClient) { this.nomClient = nomClient; }
    public void setNumClient(int numClient) { this.numClient = numClient; }
    public void setPrenomClient(String prenomClient) { this.prenomClient = prenomClient; }
    public void setMCompte(List<Compte> mCompte) { this.mCompte = mCompte; }

    @Override
    public void close() {
        if (fileHandler != null) {
            LOGGER.removeHandler(fileHandler);
            fileHandler.close();
            fileHandler = null;
        }
    }
}
