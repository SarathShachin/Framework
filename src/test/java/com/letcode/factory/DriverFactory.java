package com.letcode.factory;

import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.openqa.selenium.firefox.FirefoxDriver;
import org.openqa.selenium.firefox.FirefoxOptions;
import org.openqa.selenium.edge.EdgeDriver;
import org.openqa.selenium.edge.EdgeOptions;

import com.letcode.utils.ConfigReader;

public class DriverFactory {

    public static WebDriver initDriver(String browserName) {

        WebDriver driver;

        // Read headless flag from config.properties
        String headless = ConfigReader.getProperty("headless");

        switch (browserName.toLowerCase()) {

        case "chrome":
            ChromeOptions chromeOptions = new ChromeOptions();

            if ("yes".equalsIgnoreCase(headless)) {
                chromeOptions.addArguments("--headless=new");
                chromeOptions.addArguments("--disable-gpu");
                chromeOptions.addArguments("--window-size=1920,1080");
            }

            driver = new ChromeDriver(chromeOptions);
            break;

        case "edge":
            EdgeOptions edgeOptions = new EdgeOptions();

            if ("yes".equalsIgnoreCase(headless)) {
                edgeOptions.addArguments("--headless=new");
                edgeOptions.addArguments("--window-size=1920,1080");
            }

            driver = new EdgeDriver(edgeOptions);
            break;

        case "firefox":
            FirefoxOptions firefoxOptions = new FirefoxOptions();

            if ("yes".equalsIgnoreCase(headless)) {
                firefoxOptions.addArguments("--headless");
            }

            driver = new FirefoxDriver(firefoxOptions);
            break;

        default:
            throw new IllegalArgumentException("Browser not supported: " + browserName);
        }

        return driver;
    }
}
