package ma.xproce.videoservice.service;

import ma.xproce.videoservice.dao.entities.Video;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;

public interface VideoService {
    Page<Video> getVideos(Pageable pageable);
    Video getById(Long id);
    Video addVideo(Video video);
    Video updateVideo(Video video);
    boolean deleteVideo(Long id);
}
