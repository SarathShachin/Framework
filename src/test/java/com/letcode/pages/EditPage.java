package com.letcode.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

import com.letcode.base.BasePage;

public class EditPage extends BasePage {

    public EditPage(WebDriver driver) {
        super(driver);
    }

    // ===== Locators =====
    private By fullNameInput   = By.id("fullName");
    private By joinInput       = By.id("join");
    private By clearInput      = By.id("clearMe");
    private By noEditField     = By.id("noEdit");
    private By readOnlyField   = By.id("dontwrite");


    // ===== Page Actions =====

    public void enterFullName(String name) {
        log.info("Entering full name: " + name);
        driver.findElement(fullNameInput).sendKeys(name);
    }

    public void appendCountry(String text) {
        log.info("Appending text: " + text);
        driver.findElement(joinInput).sendKeys(text);
    }

    public void clearTextField() {
        log.info("Clearing input field...");
        driver.findElement(clearInput).clear();
    }

    public boolean isDisabledField() {
        log.info("Checking if element is disabled...");
        return !driver.findElement(noEditField).isEnabled();
    }

    public boolean isReadOnlyField() {
        log.info("Checking if element is read-only...");
        return driver.findElement(readOnlyField).getAttribute("readonly") != null;
    }

    public String getFullNameValue() {
        String value = driver.findElement(fullNameInput).getAttribute("value");
        log.info("Full name field value: " + value);
        return value;
    }
}
