package com.letcode.base;

import org.apache.logging.log4j.LogManager;
import org.apache.logging.log4j.Logger;
import org.openqa.selenium.WebDriver;

public class BasePage {

    protected WebDriver driver;
    protected final Logger log = LogManager.getLogger(getClass());

    public BasePage(WebDriver driver) {
        this.driver = driver;
    }
}
