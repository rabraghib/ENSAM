package ma.xproce.springdemo;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

@Controller
public class UploadController {

    @Value("${upload.destination:uploaded}")
    private String uploadDestination;

    @GetMapping("/upload")
    public String uploadPage() {
        return "upload";
    }

    @PostMapping("/upload")
    public String uploadFile(@RequestParam("file") MultipartFile file, Model model) throws IOException {

        Path directory = Path.of(uploadDestination);
        Files.createDirectories(directory);

        String filename = Path.of(file.getOriginalFilename())
                .getFileName()
                .toString();

        file.transferTo(directory.resolve(filename));

        model.addAttribute("message", "File uploaded: " + filename);

        return "upload";
    }
}