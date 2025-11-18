
package com.letcode.utils;

import java.text.SimpleDateFormat;
import java.util.Date;

import com.aventstack.extentreports.ExtentReports;
import com.aventstack.extentreports.reporter.ExtentSparkReporter;

public class ExtentManager {

    private static ExtentReports extent;
    public static String latestReportPath;

    public static ExtentReports createInstance() {

        String timestamp = new SimpleDateFormat("yyyyMMdd_HHmmss").format(new Date());
        latestReportPath = "reports/ExtentReport_" + timestamp + ".html";

        ExtentSparkReporter reporter = new ExtentSparkReporter(latestReportPath);

        reporter.config().setReportName("LetCode Automation Report");
        reporter.config().setDocumentTitle("Test Execution Summary");

        extent = new ExtentReports();
        extent.attachReporter(reporter);

        extent.setSystemInfo("Automation Engineer", "Sarath");
        extent.setSystemInfo("Framework", "Java + Selenium + TestNG");

        return extent;
    }

    public static String getLatestReportPath() {
        return latestReportPath;
    }
}
