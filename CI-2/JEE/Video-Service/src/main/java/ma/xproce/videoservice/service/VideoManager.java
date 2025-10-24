package ma.xproce.videoservice.service;

import ma.xproce.videoservice.dao.entities.Video;
import ma.xproce.videoservice.dao.repositories.VideoRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;

@Service
public class VideoManager implements VideoService {
    @Autowired
    private VideoRepository videoRepository;

    @Override
    public Page<Video> getVideos(Pageable pageable) {
        return videoRepository.findAll(pageable);
    }

    @Override
    public Video getById(Long id) {
        return videoRepository.findById(id).get();
    }

    @Override
    public Video addVideo(Video video) {
        return videoRepository.save(video);
    }

    @Override
    public Video updateVideo(Video video) {
        return videoRepository.save(video);
    }

    @Override
    public boolean deleteVideo(Long id) {
        videoRepository.deleteById(id);
        return !videoRepository.existsById(id);
    }
}
