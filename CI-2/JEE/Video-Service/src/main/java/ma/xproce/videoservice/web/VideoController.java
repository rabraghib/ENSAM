package ma.xproce.videoservice.web;

import ma.xproce.videoservice.dao.entities.Creator;
import ma.xproce.videoservice.dao.entities.Video;
import ma.xproce.videoservice.service.CreatorService;
import ma.xproce.videoservice.service.VideoService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Controller;
import org.springframework.stereotype.Repository;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;

import java.util.List;

@Controller
public class VideoController {
    @Autowired
    private VideoService videoService;

    @Autowired
    private CreatorService creatorService;


    @GetMapping("/")
    public String index() {
        return "redirect:/videos";
    }

    @GetMapping("/videos")
    public String getVideos(
        Model model, 
        @RequestParam(defaultValue = "1") int page,
        @RequestParam(defaultValue = "10") int size
    ) { 
        Page<Video> videosPage = videoService.getVideos(PageRequest.of(page-1, size));

        int totalPages = videosPage.getTotalPages();
        int[] pages = new int[totalPages];

        for (int i = 0; i < totalPages; i++) {
            pages[i] = i + 1;
        }

        model.addAttribute("videos", videosPage.getContent());
        model.addAttribute("currentPage", page);
        model.addAttribute("currentSize", size);
        model.addAttribute("totalPages", totalPages);
        model.addAttribute("pages", pages);

        return "videos";
    }

    @GetMapping("/add-video")
    public String addVideoForm(Model model) {
        List<Creator> creators = creatorService.getAll();
        model.addAttribute("creators", creators);
        return "add-video";
    }

    @PostMapping("/add-video")
    public String addVideo(Model model, @RequestParam String name, @RequestParam(name = "creator") Long creatorId, @RequestParam String url, @RequestParam String description) {
        Creator creator = creatorService.getById(creatorId);
        if (creator == null) {
            model.addAttribute("error", "creator not found");
            return "error";
        }

        Video video = new Video(null, name, url, description, creator);

        if(videoService.addVideo(video) == null) {
            model.addAttribute("error", "Failed to add video");
            return "error";
        }

        return "redirect:/videos";
    }


    @GetMapping("/edit-video")
    public String editVideoForm(Model model, @RequestParam Long id) {
        Video video = videoService.getById(id);
        List<Creator> creators = creatorService.getAll();
        model.addAttribute("video", video);
        model.addAttribute("creators", creators);
        return "edit-video";
    }

    @PostMapping("/edit-video")
    public String editVideo(Model model, @RequestParam Long id, @RequestParam String name, @RequestParam(name = "creator") Long creatorId, @RequestParam String url, @RequestParam String description) {
        Creator creator = creatorService.getById(creatorId);
        if (creator == null) {
            model.addAttribute("error", "creator not found");
            return "error";
        }

        Video video = new Video(id, name, url, description, creator);

        if(videoService.updateVideo(video) == null) {
            model.addAttribute("error", "Failed to update video");
            return "error";
        }

        return "redirect:/videos";
    }

    @PostMapping("/delete-video")
    public String deleteVideo(Model model, @RequestParam Long id) {
        if (!videoService.deleteVideo(id)) {
            model.addAttribute("error", "Failed to delete video");
            return "error";
        }
        return "redirect:/videos";
    }
}
