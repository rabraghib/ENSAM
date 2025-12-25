package ma.xproce.examblanc.dao.entities;

import jakarta.persistence.*;
import lombok.Data;
import ma.xproce.examblanc.enums.InscriptionStatus;

import java.time.LocalDate;

@Entity
@Data
public class Inscription {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private LocalDate date;
    private Double prix;

    @Enumerated(EnumType.STRING)
    private InscriptionStatus statut;

    @ManyToOne
    private Invite invite;

    @ManyToOne
    private Session session;
}
