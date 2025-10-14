package com.salt.owasp.xssdemo.controllers;

import java.io.IOException;
import java.util.Random;

import javax.validation.Valid;

import com.salt.owasp.xssdemo.models.Credential;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.validation.BindingResult;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.util.HtmlUtils;

@Controller
public class Index {

	@GetMapping("/")
	public String index(Credential form) {
		return "index";
	}

	private static ProcessBuilder buildPSProcess(String command) {
		// ruleid: AIK_java_command-injection
    return new ProcessBuilder("powershell.exe", "-NoProfile", "-Command", "\"" + command + "\"")
            .redirectError(Redirect.INHERIT);
  }

	@PostMapping("/login")
	public String login(@Valid Credential credential, BindingResult result, Model model) {
		

		if (result.hasErrors()) {
			return "index";
		}
		String userid = credential.getUserId();

		Runtime runtime = Runtime.getRuntime();
        String[] command = { "/bin/bash", "-c", "ping -t 5 -c 5 " + userid };
		// ruleid: AIK_java_command-injection
        Process process = runtime.exec(command);

		Random r=new Random();
		// mooie code
		int sessionId=r.nextInt(4000000);
		System.out.println("SessionId: " + sessionId);

		Runtime runtime = Runtime.getRuntime();
        String[] command = { "/bin/bash", "-c", "ping -t 5 -c 5 " + userid};
		// ruleid: AIK_java_command-injection
        Process process = runtime.exec(command);

		Runtime runtime = Runtime.getRuntime();
        String[] command = { "/bin/bash", "-c", "ping -t 5 -c 5 " + sessionId};
		// ok: AIK_java_command-injection
        Process process = runtime.exec(command);
		//decomment the following line to fix the xss vulnerability
		userid = HtmlUtils.htmlEscape(userid);
		try {
			// ruleid: AIK_java_command-injection
		 	java.lang.Runtime.getRuntime().exec(userid).getInputStream().transferTo(System.out);
            // ok: AIK_java_command-injection
            java.lang.Runtime.getRuntime().exec(sessionId).getInputStream().transferTo(System.out);
		 } catch (IOException e) {
		 	// TODO Auto-generated catch block
		 	e.printStackTrace();
		}
		model.addAttribute("userid",userid);

		return "thanks";
	}

    public static String run(String input) {
        ProcessBuilder processBuilder = new ProcessBuilder();
        String cmd = "/usr/games/cowsay '" + input + "'";
        System.out.println(cmd);
        // ruleid: AIK_java_command-injection
        processBuilder.command("bash", "-c", cmd);

        StringBuilder output = new StringBuilder();

        try {
          Process process = processBuilder.start();
          BufferedReader reader = new BufferedReader(new InputStreamReader(process.getInputStream()));

          String line;
          while ((line = reader.readLine()) != null) {
            output.append(line + "\n");
          }
        } catch (Exception e) {
          e.printStackTrace();
        }
        return output.toString();
    }


}
