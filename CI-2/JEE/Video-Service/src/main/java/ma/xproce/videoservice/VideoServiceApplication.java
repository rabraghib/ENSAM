package ma.xproce.videoservice;

import ma.xproce.videoservice.dao.entities.Creator;
import ma.xproce.videoservice.dao.entities.Video;
import ma.xproce.videoservice.dao.repositories.CreatorRepository;
import ma.xproce.videoservice.dao.repositories.VideoRepository;
import org.apache.catalina.User;
import org.springframework.boot.CommandLineRunner;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;

import java.util.Random;

@SpringBootApplication
public class VideoServiceApplication {

    public static void main(String[] args) {
        SpringApplication.run(VideoServiceApplication.class, args);
    }


    @Bean
    CommandLineRunner start(VideoRepository videoRepository, CreatorRepository creatorRepository) {
        return args -> {
            Random random = new Random();

            String[] names = {"Ahmed", "Mouad", "Amina", "Karim", "Yasser", "Hiba", "Hanane", "Sara", "Abdellah"};
            Creator[] creators = new Creator[names.length];

            for (int i = 0; i < names.length; i++) {
                creators[i] = creatorRepository.save(
                    new Creator(null, names[i],  names[i].toLowerCase() + "@example.com", null)
                );
            }

            for (int i = 1; i <= 100; i++) {
                videoRepository.save(
                    new Video(
                        null,
                        "Video #" + i,
                        "https://video.link/" + (123 + i),
                        "Video description...",
                        creators[random.nextInt(creators.length)]
                    )
                );
            }
        };
    }

}
