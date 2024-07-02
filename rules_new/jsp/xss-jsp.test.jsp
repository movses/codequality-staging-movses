<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Greeting Page</title>
</head>
<body>
    <h1>Welcome to My JSP Page!</h1>
    <%
        // Java code to determine the greeting message based on the current hour
        java.util.Date date = new java.util.Date();
        java.text.SimpleDateFormat sdf = new java.text.SimpleDateFormat("HH");
        int hour = Integer.parseInt(sdf.format(date));
        String greeting;

        if (hour >= 6 && hour < 12) {
            greeting = "Good Morning!";
        } else if (hour >= 12 && hour < 18) {
            greeting = "Good Afternoon!";
        } else if (hour >= 18 && hour < 22) {
            greeting = "Good Evening!";
        } else {
            greeting = "Good Night!";
        }
    %>
    // ruleid: AIK_jsp_xss
    <p><%= request.getParameter('hi') %></p>
</body>
</html>
