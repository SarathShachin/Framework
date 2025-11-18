package com.letcode.pages;

import java.time.Duration;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.ExpectedConditions;
import org.openqa.selenium.support.ui.WebDriverWait;

import com.letcode.base.BasePage;

public class HomePage extends BasePage {

    public HomePage(WebDriver driver) {
        super(driver);
    }

    private By editCard = By.xpath("//a[normalize-space()='Edit']");
    private By clickCard = By.xpath("//a[normalize-space()='Click']");
    private By dropdownCard = By.xpath("//a[normalize-space()='Drop-Down']");
    private By testCardContainer = By.cssSelector("app-menu .card");

    public void waitForHomePage() {
        log.info("Waiting for Home Page to load...");
        new WebDriverWait(driver, Duration.ofSeconds(10))
                .until(ExpectedConditions.visibilityOfElementLocated(testCardContainer));
    }

    public void openEditPage() {
        log.info("Opening Edit Page...");
        waitForHomePage();
        driver.findElement(editCard).click();
    }

    public void openClickPage() {
        log.info("Opening Click Page...");
        waitForHomePage();
        driver.findElement(clickCard).click();
    }

    public void openDropdownPage() {
        log.info("Opening Dropdown Page...");
        waitForHomePage();
        driver.findElement(dropdownCard).click();
    }
}
