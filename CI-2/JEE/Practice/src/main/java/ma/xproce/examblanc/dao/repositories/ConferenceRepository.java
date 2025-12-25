package ma.xproce.examblanc.dao.repositories;

import ma.xproce.examblanc.dao.entities.Conference;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.Collection;

public interface ConferenceRepository extends JpaRepository<Conference, Long> {

    Collection<Conference> findBySession(String session);
}
