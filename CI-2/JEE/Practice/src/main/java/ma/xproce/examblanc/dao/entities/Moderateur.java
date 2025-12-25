package ma.xproce.examblanc.dao.entities;

import jakarta.persistence.*;
import lombok.Data;

import java.util.Collection;

@Entity
@Data
public class Moderateur extends Participant {
    private String specialty;

    @OneToMany(mappedBy = "moderateur")
    private Collection<Session> sessions;
}
