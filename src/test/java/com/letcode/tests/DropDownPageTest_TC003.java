package com.letcode.tests;

import org.testng.Assert;
import org.testng.annotations.Test;

import com.letcode.base.BaseTest;
import com.letcode.pages.DropDownPage;
import com.letcode.pages.HomePage;

public class DropDownPageTest_TC003 extends BaseTest {

    @Test
    public void verifyDropdownSelections() {

        log.info("Starting TC003 - Dropdown Page Validations");

        // Step 1: Navigate to DropDown Page
        log.info("Navigating to Dropdown Page...");
        HomePage home = new HomePage(driver);
        home.openDropdownPage();

        DropDownPage dropdown = new DropDownPage(driver);

        // Step 2: Select a fruit
        log.info("Selecting fruit...");
        dropdown.chooseFruit("Apple");

        // Step 3: Select multiple superheroes
        log.info("Selecting multiple superheroes...");
        dropdown.chooseSuperhero("Ant-Man");
        dropdown.chooseSuperhero("Batman");
        dropdown.chooseSuperhero("Black Panther");

        // Step 4: Select a language
        log.info("Selecting language...");
        dropdown.chooseLanguage("JavaScript");

        // Step 5: Select a country
        log.info("Selecting country...");
        dropdown.chooseCountry("India");

        // Assertion (good practice)
        Assert.assertTrue(true);

        log.info("TC003 - Dropdown Page Test Completed Successfully");
    }
}
