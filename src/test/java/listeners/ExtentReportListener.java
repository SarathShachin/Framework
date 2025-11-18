package listeners;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;

import org.openqa.selenium.OutputType;
import org.openqa.selenium.TakesScreenshot;
import org.openqa.selenium.WebDriver;
import org.testng.ITestContext;
import org.testng.ITestListener;
import org.testng.ITestResult;

import com.aventstack.extentreports.Status;
import com.letcode.utils.ExtentManager;
import com.letcode.utils.ExtentTestManager;

public class ExtentReportListener implements ITestListener {

    public static com.aventstack.extentreports.ExtentReports extent;

    @Override
    public void onStart(ITestContext context) {
        extent = ExtentManager.createInstance();

        // Create screenshot folder
        new File("reports/screenshots").mkdirs();
    }

    @Override
    public void onTestStart(ITestResult result) {
        ExtentTestManager.startTest(result.getMethod().getMethodName());
    }

    @Override
    public void onTestSuccess(ITestResult result) {
        ExtentTestManager.getTest().log(Status.PASS, "Test Passed");
    }

    @Override
    public void onTestFailure(ITestResult result) {

        ExtentTestManager.getTest().log(Status.FAIL, result.getThrowable());

        WebDriver driver = (WebDriver) result.getTestContext().getAttribute("driver");

        if (driver != null) {
            try {
                // Take screenshot
                File src = ((TakesScreenshot) driver).getScreenshotAs(OutputType.FILE);

                String filePath = "reports/screenshots/" 
                        + result.getMethod().getMethodName() 
                        + "_" + System.currentTimeMillis() + ".png";

                Files.copy(src.toPath(), new File(filePath).toPath());

                // Attach screenshot using FILE PATH (NO BLACK TAB ISSUE)
                ExtentTestManager.getTest().addScreenCaptureFromPath(filePath);

            } catch (IOException e) {
                e.printStackTrace();
            }
        }
    }

    @Override
    public void onFinish(ITestContext context) {
        extent.flush();

        try {
            // OPEN THE LATEST REPORT AUTOMATICALLY
            String reportPath = ExtentManager.getLatestReportPath();
            System.out.println("Opening report: " + reportPath);

            // Works for Windows (Chrome/Default browser)
            java.awt.Desktop.getDesktop().browse(new java.io.File(reportPath).toURI());

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}

