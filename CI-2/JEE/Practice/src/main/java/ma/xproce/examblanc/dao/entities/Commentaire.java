package ma.xproce.examblanc.dao.entities;

import jakarta.persistence.*;
import lombok.Data;

import java.time.LocalDate;

@Entity
@Data
public class Commentaire {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private LocalDate date;
    private String contenu;
    private int nombreLikes;

    @ManyToOne
    private Participant author;

    @ManyToOne
    private Conference conference;
}
