package com.letcode.pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.Select;

import com.letcode.base.BasePage;

public class DropDownPage extends BasePage {

    public DropDownPage(WebDriver driver) {
        super(driver);
    }

    // ===== Locators =====
    private By selectFruit      = By.id("fruits");
    private By multiSelectHero  = By.id("superheros");
    private By selectLanguage   = By.id("lang");
    private By selectCountry    = By.id("country");

    // ===== Actions =====

    public void chooseFruit(String fruit) {
        log.info("Selecting fruit: " + fruit);
        Select d = new Select(driver.findElement(selectFruit));
        d.selectByVisibleText(fruit);
    }

    public void chooseSuperhero(String hero) {
        log.info("Selecting superhero: " + hero);
        Select d = new Select(driver.findElement(multiSelectHero));
        d.selectByVisibleText(hero);
    }

    public void chooseLanguage(String language) {
        log.info("Selecting language: " + language);
        Select d = new Select(driver.findElement(selectLanguage));
        d.selectByVisibleText(language);
    }

    public void chooseCountry(String country) {
        log.info("Selecting country: " + country);
        Select d = new Select(driver.findElement(selectCountry));
        d.selectByVisibleText(country);
    }
}
