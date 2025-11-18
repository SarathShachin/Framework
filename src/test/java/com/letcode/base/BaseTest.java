package com.letcode.base;

import java.time.Duration;

import org.apache.logging.log4j.LogManager;
import org.apache.logging.log4j.Logger;
import org.openqa.selenium.WebDriver;
import org.testng.ITestContext;
import org.testng.annotations.AfterMethod;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.Optional;
import org.testng.annotations.Parameters;

import com.letcode.factory.DriverFactory;
import com.letcode.utils.ConfigReader;

public class BaseTest {

    public WebDriver driver;
    public Logger log = LogManager.getLogger(BaseTest.class);
    

    @BeforeMethod
    @Parameters("browser")
    public void setUp(@Optional("chrome") String browserName, ITestContext context) {
        
        driver = DriverFactory.initDriver(browserName);
        context.setAttribute("driver", driver);

        log.info("===== Test Started =====");

        ConfigReader config = new ConfigReader();
        String url = config.getProperty("url");

        driver.manage().window().maximize();
        driver.manage().timeouts().implicitlyWait(Duration.ofSeconds(10));

        driver.get(url);
    }



    @AfterMethod
    public void tearDown() {
        if (driver != null) {
            log.info("Closing Browser...");
            driver.quit();
        }
        log.info("===== Test Finished =====");
    }
}
