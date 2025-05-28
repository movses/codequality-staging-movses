<%@page import="com.abc.portal.login.model.*"%>
<%@ page import="com.abc.portal.login.SessionParam" %>
<%@taglib prefix="c" uri="http://java.sun.com/jsp/jstl/core"%>
<%@ taglib prefix="generic" tagdir="/WEB-INF/tags"%>

// ok: AIK_java_no-scriptlets
<%-- messages --%>
  
<c:forEach items="${it.messages}" var="msg">
	<generic:singlemessage msg="${msg}" />
</c:forEach>
// ruleid: AIK_java_no-scriptlets
<%
	String msgKey = request.getParameter("msg");
	if (msgKey != null) {
		SessionModel sessionModel = (SessionModel) request.getSession().getAttribute(SessionParam.SESSIONMODEL_KEY);
		Message msg = sessionModel.pullMessage(msgKey);
		pageContext.setAttribute("sessionMsg", msg);
	}
	
%>
<c:if test="${!empty sessionMsg}">
	<generic:singlemessage msg="${sessionMsg}" />
</c:if>
