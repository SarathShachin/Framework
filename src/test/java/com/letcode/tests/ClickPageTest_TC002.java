package com.letcode.tests;

import org.testng.Assert;
import org.testng.annotations.Test;

import com.letcode.base.BaseTest;
import com.letcode.pages.ClickPage;
import com.letcode.pages.HomePage;

public class ClickPageTest_TC002 extends BaseTest {

    @Test
    public void verifyClickPageActions() {

        log.info("Starting TC002 - Click Page Validations");

        HomePage home = new HomePage(driver);
        log.info("Opening Click Page...");
        home.openClickPage();

        ClickPage clickPage = new ClickPage(driver);

        // Step 1: Position
        log.info("Validating button position...");
        var position = clickPage.getButtonPosition();
        Assert.assertTrue(position.getX() > 0 && position.getY() > 0);

        // Step 2: Color
        log.info("Validating button color...");
        String color = clickPage.getButtonColor();
        Assert.assertNotNull(color);

        // Step 3: Size
        log.info("Validating button size...");
        String size = clickPage.getButtonSize();
        Assert.assertNotNull(size);

        // Step 4: Disabled state
        log.info("Validating disabled button state...");
        boolean isEnabled = clickPage.isButtonEnabled();
        Assert.assertFalse(isEnabled);

        log.info("TC002 Completed Successfully");
    }
}
