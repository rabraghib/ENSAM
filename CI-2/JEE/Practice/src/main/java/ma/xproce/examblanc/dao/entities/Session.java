package ma.xproce.examblanc.dao.entities;

import jakarta.persistence.*;
import lombok.Data;

import java.util.Collection;

@Entity
@Data
public class Session {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String nom;

    @ManyToOne
    private Moderateur moderateur;

    @ManyToOne
    private Salle salle;


    @OneToMany(mappedBy = "session", cascade = CascadeType.ALL, orphanRemoval = true)
    private Collection<Conference> conferences;

    @OneToMany(mappedBy = "session")
    private Collection<Inscription> inscriptions;
}
