/**
 * AUTOMATIC GOOGLE FORM GENERATOR FOR BLINKIT CUSTOMER RESEARCH
 * 
 * Instructions to create your Google Form automatically in 5 seconds:
 * 1. Open Google Apps Script: https://script.google.com/create
 * 2. Delete any default code, paste this ENTIRE code block into the editor.
 * 3. Click "Save" (Ctrl+S or Cmd+S) and then click "Run" at the top.
 * 4. Grant permissions when prompted.
 * 5. Check your execution log — your shareable Google Form link will be generated!
 */

function createBlinkitGoogleForm() {
  // 1. Create a new Google Form
  var form = FormApp.create("Blinkit Customer Shopping & Category Exploration Survey");
  
  // 2. Set Form Description
  form.setDescription(
    "Quick 10-question customer research survey for Blinkit users. Takes less than 2 minutes. " +
    "Your feedback helps us understand shopping habits and improve product discovery!"
  );
  
  form.setCollectEmail(false);

  // Participant Name (Short Text)
  form.addTextItem()
      .setTitle("Your Name / Participant ID (Optional)")
      .setRequired(false);

  // Q1: Order Frequency (Multiple Choice)
  form.addMultipleChoiceItem()
      .setTitle("1. How often do you order from quick-commerce apps (Blinkit, Zepto, Swiggy Instamart, BigBasket)?")
      .setChoiceValues([
        "Daily",
        "3–5 times a week",
        "1–2 times a week",
        "Less than once a week"
      ])
      .setRequired(true);

  // Q2: Current Categories Bought (Checkboxes)
  form.addCheckboxItem()
      .setTitle("2. Which product categories do you CURRENTLY buy on quick-commerce apps? (Select all that apply)")
      .setChoiceValues([
        "Daily Groceries & Fresh Produce (Milk, Eggs, Vegetables)",
        "Snacks, Chocolates & Cold Drinks",
        "Household Essentials & Cleaning Products",
        "Electronics & Mobile Accessories (Chargers, Cables, Earphones)",
        "Beauty, Skincare & Personal Care",
        "Home & Kitchen Appliances / Utensils",
        "Stationery, Office & Party Supplies"
      ])
      .setRequired(true);

  // Q3: Primary Way of Finding Products (Multiple Choice)
  form.addMultipleChoiceItem()
      .setTitle("3. When you open the Blinkit app, what is your primary way of finding products?")
      .setChoiceValues([
        "Direct Search Bar: I immediately type the exact item name",
        "Re-Order List: I go straight to 'Past Purchases' or order history",
        "Home Screen Banners: I click on promotional banners/deals",
        "Category Browsing: I browse through category menu tabs"
      ])
      .setRequired(true);

  // Q4: Main Reason for Repeatedly Buying Same Categories (Checkboxes)
  form.addCheckboxItem()
      .setTitle("4. What is the main reason you repeatedly buy the SAME categories (Groceries/Snacks) and rarely explore new ones? (Select top 2)")
      .setChoiceValues([
        "Muscle Memory: I open the app only for urgent pantry needs and checkout in <60 seconds",
        "Lack of Trust: I fear receiving defective non-grocery items with no easy return policy",
        "Unawareness: I don't realize Blinkit delivers electronics, beauty, or home goods",
        "Price Hesitancy: Non-grocery items seem expensive without introductory deals",
        "Prefer Amazon/Stores: I default to buying non-grocery items on Amazon or offline stores"
      ])
      .setRequired(true);

  // Q5: Biggest Hesitation (Multiple Choice)
  form.addMultipleChoiceItem()
      .setTitle("5. What is your BIGGEST hesitation when considering non-grocery items (Electronics, Beauty, Home) on Blinkit?")
      .setChoiceValues([
        "Unclear or missing return/replacement policy for defective items",
        "Lack of verified customer ratings and written reviews",
        "No real product photographs or detailed specs",
        "Fear of non-authentic or counterfeit items",
        "High price without sample trial options"
      ])
      .setRequired(true);

  // Q6: Must-Have Product Information (Checkboxes)
  form.addCheckboxItem()
      .setTitle("6. What information MUST be present on the product detail page before you buy from a NEW category? (Select top 2)")
      .setChoiceValues([
        "Verified Buyer Ratings & Written Reviews",
        "Prominent '7-Day Easy Replacement Guarantee' Badge",
        "Real Customer Photographs (not stock brand graphics)",
        "100% Brand Authenticity Certificate",
        "Detailed Specs, Dimensions & Usage Instructions"
      ])
      .setRequired(true);

  // Q7: Top Encouraging Incentive (Multiple Choice)
  form.addMultipleChoiceItem()
      .setTitle("7. Which incentive would MOST encourage you to buy from a new product category for the first time?")
      .setChoiceValues([
        "Guaranteed 7-Day Replacement Policy Badge on the product page",
        "Low-Cost ₹49–₹99 Mini Sample Trial Packs",
        "20% First-Time Category Exploration Discount at checkout",
        "Verified Customer Reviews & Real Product Photos"
      ])
      .setRequired(true);

  // Q8: Trial Sample Packs Interest (Multiple Choice)
  form.addMultipleChoiceItem()
      .setTitle("8. If Blinkit introduced ₹49–₹99 mini sample trial packs in Beauty, Personal Care, or Gourmet Snacks, would you try them?")
      .setChoiceValues([
        "Yes, definitely! I love trying low-cost sample sizes",
        "Maybe, but only for brands I already recognize",
        "No, I prefer buying standard full-size packages"
      ])
      .setRequired(true);

  // Q9: Reaction to Checkout Nudges (Multiple Choice)
  form.addMultipleChoiceItem()
      .setTitle("9. When building your cart, how do you react to checkout recommendations or popup widgets suggesting extra items?")
      .setChoiceValues([
        "Ignore & Close: I ignore them completely to checkout as fast as possible",
        "Relevant Only: I check them only if directly relevant (e.g. cable with charger)",
        "Discount Driven: I occasionally add items if there is an attractive discount",
        "Annoying: I find popups annoying and prefer clean checkout"
      ])
      .setRequired(true);

  // Q10: Blinkit vs Amazon Preference (Multiple Choice)
  form.addMultipleChoiceItem()
      .setTitle("10. For non-grocery items (e.g. phone charger, skincare, notebooks), when would you PREFER buying them on Blinkit instead of Amazon?")
      .setChoiceValues([
        "Instant Need Only: Only when I need emergency 10-minute delivery",
        "If Trust Exists: Whenever Blinkit provides clear 7-day returns & verified PDP reviews",
        "Price Match: Whenever the price is equal to or lower than Amazon",
        "Never: I always prefer Amazon or retail stores for non-grocery items"
      ])
      .setRequired(true);

  // Log Form Links
  Logger.log("====================================================");
  Logger.log("GOOGLE FORM CREATED SUCCESSFULLY!");
  Logger.log("Published Form Link (Share with respondents): " + form.getPublishedUrl());
  Logger.log("Edit Form Link (For your Google Drive): " + form.getEditUrl());
  Logger.log("====================================================");
}
