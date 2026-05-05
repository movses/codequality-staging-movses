/**
 * OWASP Benchmark Project v1.2
 *
 * <p>This file is part of the Open Web Application Security Project (OWASP) Benchmark Project. For
 * details, please see <a
 * href="https://owasp.org/www-project-benchmark/">https://owasp.org/www-project-benchmark/</a>.
 *
 * <p>The OWASP Benchmark is free software: you can redistribute it and/or modify it under the terms
 * of the GNU General Public License as published by the Free Software Foundation, version 2.
 *
 * <p>The OWASP Benchmark is distributed in the hope that it will be useful, but WITHOUT ANY
 * WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR
 * PURPOSE. See the GNU General Public License for more details.
 *
 * @author Nick Sanidas
 * @created 2015
 */
package org.owasp.benchmark.testcode;

import java.io.IOException;
import javax.servlet.ServletException;
import javax.servlet.annotation.WebServlet;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

@WebServlet(value = "/cmdi-00/Benchmark00293")
public class Benchmark00293 extends HttpServlet {

    private static final long serialVersionUID = 1L;

    @Override
    public void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
	    ProcessBuilder pb = new ProcessBuilder();
        // ok: AIK_java_command-injection
        pb.command("echo Hello World");
        doPost(request, response);
    }

    @Override
    public void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        response.setContentType("text/html;charset=UTF-8");

        String param = "";
        java.util.Enumeration<String> headers = request.getHeaders("Benchmark00293");

        if (headers != null && headers.hasMoreElements()) {
            param = headers.nextElement(); // just grab first element
        }

        // URL Decode the header value since req.getHeaders() doesn't. Unlike req.getParameters().
        param = java.net.URLDecoder.decode(param, "UTF-8");

        String bar = "";
        if (param != null) {
            bar =
                    new String(
                            org.apache.commons.codec.binary.Base64.decodeBase64(
                                    org.apache.commons.codec.binary.Base64.encodeBase64(
                                            param.getBytes())));
        }

        java.util.List<String> argList = new java.util.ArrayList<String>();

        String osName = System.getProperty("os.name");
        if (osName.indexOf("Windows") != -1) {
            // On Windows, use cmd.exe and pass the value as a separate argument
            argList.add("cmd.exe");
            argList.add("/c");
            argList.add("echo");
            argList.add(bar);
        } else {
            // On non-Windows, avoid invoking a shell; call echo directly
            argList.add("/bin/echo");
            argList.add(bar);
        }

        ProcessBuilder pb = new ProcessBuilder();
        // ruleid: AIK_java_command-injection
        pb.command(argList);

        try {
            Process p = pb.start();
            org.owasp.benchmark.helpers.Utils.printOSCommandResults(p, response);
        } catch (IOException e) {
            System.out.println(
                    "Problem executing cmdi - java.lang.ProcessBuilder(java.util.List) Case");
            throw new ServletException(e);
        }
    }
}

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

    @GetMapping(
            value = "/image",
            produces = MediaType.IMAGE_JPEG_VALUE
    )
    public @ResponseBody
    String proxyUrlWithCurl(@RequestParam String url) throws IOException, InterruptedException {
        File temporaryJpgFile = new File(String.format("/tmp/img-%d.jpg", System.currentTimeMillis()));

        Span curlSpan = tracer.buildSpan("/image")
                .withTag("peer.address", url) // we use this instead of url because it technically does not need to be one
                .withTag(Tags.COMPONENT, "curl")
                .withTag(Tags.SPAN_KIND, Tags.SPAN_KIND_CLIENT)
                .start();

        /*
         * VULNERABLE CODE BELOW
         * it's never a good idea to not sanitize a user controlled URL
         */
        String[] command = {"/bin/sh", "-c", "curl --silent -S " + url + " --max-time 10 --output " + temporaryJpgFile.getAbsolutePath()};
        // ruleid: AIK_java_command-injection
        ProcessBuilder processBuilder = new ProcessBuilder(command);
        processBuilder.directory(new File("/home/"));
        Process process = processBuilder.start();

        BufferedReader err = new BufferedReader(new InputStreamReader(process.getErrorStream()));

        String errline;
        while ((errline = err.readLine()) != null) {
            logger.warn("ERR: {}", errline);
        }

        /*
         * wait until process completes, this should be always after the
         * input_stream of ProcessBuilder is read to avoid deadlock
         * situations
         */
        process.waitFor();

        // close the buffered readers
        err.close();

        /* exit code can be obtained only after process completes, 0
         * indicates a successful completion
         */
        int exitCode = process.exitValue();
        logger.info("curl exit code: {}", exitCode);
        curlSpan.log("curl exit code: " + exitCode);

        // finally destroy the process
        process.destroy();
        if (exitCode != 0) {
            curlSpan.setTag(Tags.ERROR, true);
        }
        curlSpan.finish();

        FileInputStream fis = new FileInputStream(temporaryJpgFile);

        byte[] bytes = IOUtils.toByteArray(fis);

        String base64Image = encodeBase64(bytes);
        Files.deleteIfExists(temporaryJpgFile.toPath());

        return String.format("data:image/jpg;base64,%s", base64Image);
    }

}