package ma.xproce.examblanc.web;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class SessionController {

    @GetMapping("/")
    public String getSessions() {
        return "sessions";
    }

}
