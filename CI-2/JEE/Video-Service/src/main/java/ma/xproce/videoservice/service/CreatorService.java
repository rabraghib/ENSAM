package ma.xproce.videoservice.service;

import ma.xproce.videoservice.dao.entities.Creator;

import java.util.List;

public interface CreatorService {

    List<Creator> getAll();
    Creator getById(Long id);
}
