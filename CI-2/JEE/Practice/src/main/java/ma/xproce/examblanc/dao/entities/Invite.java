package ma.xproce.examblanc.dao.entities;

import jakarta.persistence.Entity;
import jakarta.persistence.OneToMany;
import lombok.Data;

import java.util.Collection;

@Entity
@Data
public class Invite extends Participant {
    private String affiliation;

    @OneToMany(mappedBy = "invite")
    private Collection<Inscription> inscriptions;
}
