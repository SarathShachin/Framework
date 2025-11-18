package com.letcode.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.Point;
import org.openqa.selenium.WebDriver;

import com.letcode.base.BasePage;

public class ClickPage extends BasePage {

    public ClickPage(WebDriver driver) {
        super(driver);
    }

    // ===== Locators =====
    private By homeBtn      = By.id("home");
    private By positionBtn  = By.id("position");
    private By colorBtn     = By.id("color");
    private By sizeBtn      = By.id("property");
    private By disabledBtn  = By.id("isDisabled");

    // ===== Actions =====

    public void clickHome() {
        log.info("Clicking the Home button...");
        driver.findElement(homeBtn).click();
    }

    public Point getButtonPosition() {
        log.info("Getting button position (X,Y)...");
        return driver.findElement(positionBtn).getLocation();
    }

    public String getButtonColor() {
        log.info("Getting background color of button...");
        return driver.findElement(colorBtn).getCssValue("background-color");
    }

    public String getButtonSize() {
        log.info("Getting button size (Height & Width)...");
        int h = driver.findElement(sizeBtn).getSize().getHeight();
        int w = driver.findElement(sizeBtn).getSize().getWidth();
        return "Height=" + h + ", Width=" + w;
    }

    public boolean isButtonEnabled() {
        log.info("Checking if button is enabled...");
        return driver.findElement(disabledBtn).isEnabled();
    }
}
