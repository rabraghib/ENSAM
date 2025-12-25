package ma.xproce.examblanc.dao.entities;

import jakarta.persistence.*;
import lombok.Data;
import ma.xproce.examblanc.enums.Gender;

import java.util.Collection;

@Entity
@Data
@Inheritance(strategy = InheritanceType.JOINED)
public abstract class Participant {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String nom;
    private String email;

    @Enumerated(EnumType.STRING)
    private Gender gender;

    private String photoUrl;

    @OneToMany(mappedBy = "author")
    private Collection<Commentaire> comments;

}
