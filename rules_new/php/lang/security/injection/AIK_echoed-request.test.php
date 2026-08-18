<?php
// ok: AIK_echoed-request
echo "yyy provider=", he($_POST["provider"]), ";senderaddr= " .he($senderaddr) . "<br/>";

// ok: AIK_echoed-request
echo "yyy provider=", htmlentities($_POST["provider"]), ";senderaddr= " .htmlentities($senderaddr) . "<br/>";

// ruleid: AIK_echoed-request
echo "yyy provider=", ($_POST["provider"]), ";senderaddr= " .($senderaddr) . "<br/>";

$sel_month      = isset($_REQUEST['sel_month']) ? date("Y-m", $_REQUEST['sel_month']) : date("Y-m");
$sel_month_ts   = strtotime($sel_month);
$sel_week_start = isset($_REQUEST['sel_week_start']) ? $_REQUEST['sel_week_start'] : $start;
$end            = strtotime("next sunday", $sel_week_start);

$start_date = date("Y-m-d", $sel_week_start);
$end_date   = date("Y-m-d", $end);

// ok: AIK_echoed-request
echo $start_date;

// Header label at center of the page

$display_heading = "<h6 class='text-center'>"._("Birthdays for the week of")."&nbsp;&nbsp;<span class='font-weight-bold'>".date($preferred_date_format, $sel_week_start)."</span>&nbsp;&nbsp;"._('to')."&nbsp;&nbsp;<span class='font-weight-bold'>".date($preferred_date_format, $end)."</span></h6>";
$display_heading .= "
    <div class='d-flex justify-content-center'>
        <a class='button button-sm button-blue' href='?birthdays-iframe.php&view_month=1&sel_month=".$sel_month_ts."' role='button'>View Month</a>
    </div>";

$view = isset($_REQUEST['view_month']) ? (($_REQUEST['view_month'] == 1) ? "month" : "week") : "week";

if ($view == 'month') {

    $sel_month_object = date_create($sel_month);
    $sel_month_object->modify("first day of this month");
    $start_date = date("Y-m-d", $sel_month_object->getTimestamp());
    $sel_month_object->modify("last day of this month");
    $end_date   = date("Y-m-d", $sel_month_object->getTimestamp());

    $display_heading = "<h6>"._("Birthdays for the month of")."&nbsp;<span class='font-weight-bold'>".date("F", $sel_month_ts)."</span></h6>";

    
// ok: AIK_echoed-request
    echo $display_heading;

    $display_heading .= "
        <div class='d-flex justify-content-center'>
            <a class='button button-sm button-blue' href='?birthdays-iframe.php&sel_week_start=".$sel_week_start."' role='button'>"._('View Week')."</a>
        </div>";
}

 



?>



<div class="bootstrap" style="padding: 24px; background-color: var(--axc-grey-extra-light);">

    <div class="d-flex justify-content-between">
      
// ruleid: AIK_echoed-request
        <div><?= $display_heading ?></div>

session_start();
require_once('conn.php'); ?>
<?php require_once('chksess.php'); ?>
<?php require_once('pathinc.php');
$_SESSION['selected_assignment_type'] = 'toolkit';

if(!is_numeric($_GET['course']) and $_GET['course'] > 0) {
	$group_id = $_GET['course'];
}

?>

  <td width="10%">
             	<div class="table_column_wrapper table_column_wrapper_height" style="">
  // ruleid: AIK_echoed-request
					<a class="ml_student_list_user_action clear_formating" href="ml_toolkit_student_list.php?type=mock_job&course=<?php echo $group_id; ?>&page=0&status=not_attempted" rel_name="Mock Job Applications" rel_status="Not Attempted" rel_type="toolkit" ><?php echo ($total_stud - $mock_job_att - $mock_job_com); /* Completed will be a part of attempted */ ?></a>
             	</div>
             </td>

if(is_numeric($_GET['course2']) and $_GET['course2'] > 0) {
	$group_id2 = $_GET['course2'];
}

?>

  <td width="10%">
  // ok: AIK_echoed-request
             	<div class="table_column_wrapper table_column_wrapper_height" style="">
					<a class="ml_student_list_user_action clear_formating" href="ml_toolkit_student_list.php?type=mock_job&course=<?php echo $group_id2; ?>&page=0&status=not_attempted" rel_name="Mock Job Applications" rel_status="Not Attempted" rel_type="toolkit" ><?php echo ($total_stud - $mock_job_att - $mock_job_com); /* Completed will be a part of attempted */ ?></a>
             	</div>
             </td>