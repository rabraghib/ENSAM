package ma.xproce.videoservice.service;

import ma.xproce.videoservice.dao.entities.Creator;
import ma.xproce.videoservice.dao.repositories.CreatorRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class CreatorManager implements  CreatorService {
    @Autowired
    private CreatorRepository creatorRepository;

    @Override
    public List<Creator> getAll() {
        return creatorRepository.findAll();
    }

    @Override
    public Creator getById(Long id) {
        return creatorRepository.findById(id).get();
    }
}
