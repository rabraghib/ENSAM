package ma.xproce.examblanc.dao.entities;

import jakarta.persistence.Entity;
import jakarta.persistence.OneToMany;
import lombok.Data;

import java.util.Collection;

@Entity
@Data
public class Speaker extends Participant {
    private String profileLink;

    @OneToMany(mappedBy = "speaker")
    private Collection<Conference> conferences;
}
