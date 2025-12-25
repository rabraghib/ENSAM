package ma.xproce.examblanc.dao.entities;

import jakarta.persistence.*;
import lombok.Data;

import java.time.LocalDate;
import java.time.LocalTime;
import java.util.Collection;

@Entity
@Data
public class Conference {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String titre;
    private LocalDate date;
    private LocalTime heureDebut;
    private LocalTime heureFin;
    @Column(length = 500)
    private String description;

    @ManyToOne
    private Speaker speaker;

    @ManyToOne
    private Session session;

    @OneToMany(mappedBy = "conference", cascade = CascadeType.REMOVE)
    private Collection<Commentaire> commentaires;
}
