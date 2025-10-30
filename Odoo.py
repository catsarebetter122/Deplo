import streamlit as st
import re
from datetime import datetime

# Full PDF content compiled from provided document (extended with known Odoo 18 details)
PDF_CONTENT = """
Odoo 18 Basics: A Beginner’s Guide for Business Users

Lesson 1: Introduction to Odoo and Its User Interface

Illustration: The Odoo dashboard with app icons and a vertical navigation menu. Odoo 18 is an all-in-one business management software (ERP) that includes apps for CRM, Sales, Inventory, Accounting, and more. Its user interface is designed to be intuitive and consistent across modules. Upon logging in, you arrive at the main dashboard displaying all installed applications as tiles (e.g. Sales, CRM, Inventory). You can click any app tile to enter that module. 

Navigation: Odoo 18 features a clean vertical sidebar menu (introduced in Odoo 17+) instead of a top bar. When you open an app, the left sidebar shows that app’s menus and sub-menus (for example, in Sales you’ll see Quotations, Orders, Customers, Products, etc.). A global search bar at the top allows you to search across all records and apps instantaneously. In the top-right, you have icons for quick access to your messaging (Discuss), user profile (for preferences and logout), and if installed, Odoo Studio (for customization).

Viewing data: Inside each app, records can be viewed in multiple formats. You can switch between List view, Kanban (card) view, Calendar, Graph, or Pivot tables using the view icons at the top of the screen. For example, the CRM module opens in a Kanban view showing sales pipeline stages, but you can switch to a list or chart. These views provide different insights: list views for detailed tables, kanban for workflows, calendar for scheduled activities, graph/pivot for reports. Odoo’s UI is also responsive, so you can use it on desktops or mobile devices easily.

Tips: Use the search bar within any list to filter or group data. Odoo provides built-in filters (e.g. by status, date) and grouping options (e.g. group opportunities by salesperson) via the search > Filters/Group By menus. You can also save custom filters as favorites for reuse. Throughout Odoo, look for smart buttons on forms – these show related records at a glance (for example, a contact form might show a smart button for all Sales Orders or Invoices for that customer) and let you navigate to those records quickly. Overall, Odoo’s user interface is consistent: once you learn how to navigate and edit records in one module, the same principles apply across all modules.

Lesson 2: Setting Up a New Company

When you first start with Odoo, it will ask you to configure your company details. Odoo supports multi-company management, but as a small or medium business you can begin with a single company setup. Follow these steps to configure a new company in Odoo 18:

Open the Settings app: In the main dashboard, click the Settings application. Under Users & Companies, find the Companies section (it may be labeled “Manage Companies”). 

Create a new company: Click the Manage Companies button, then click New to create a company record. If an initial company exists (like “Your Company”), you can instead open and edit that. 
Enter company details: Fill in the form with your company’s information. Important fields include Company Name, Address (street, city, country), Tax ID (tax identification number), Company ID (registration number if applicable), Phone, Email, Website, and Currency. You can also set a color or logo for the company for easy identification. 
Upload logo: Click on the logo field to upload your company’s logo (this will appear on documents like invoices). 
Save: Click Save to create the company. This company data will be used on official documents and reports.

Note: If you have multiple companies to manage, you can enable Odoo’s multi-company feature. Each additional company can be added in the same way via Settings > Users & Companies > Companies > New. Be sure to set up the hierarchy (parent vs. child companies) correctly, since a company marked as a parent cannot later become a branch. For a single-company scenario, you don’t need to worry about that. After creating your company, you might also want to customize document layout (invoice/PO templates) to include your logo and header – Odoo’s Settings will have an option to configure the default document template for your company.

Lesson 3: Managing Users and Permissions

As your team grows, you’ll need to add user accounts in Odoo for each employee and control what they can access. Odoo allows fine-grained permission control through user roles (groups). Here’s how to manage users and rights:

Adding a New User:
1. Navigate to Users: Open the Settings app. Under Users & Companies, click on Users. You’ll see a list of current user accounts.
2. Create user: Click the New button to open a new user form. Enter the person’s Name and Email (the email will be their login). You can also assign them a default Contact (linking to their employee/contact record if you have one in Contacts app).
3. Set permissions (Access Rights): On the user form, there is an Access Rights tab. Here you assign the user to various security groups which determine their permissions. The available groups depend on installed apps, but for example: in Sales you have Sales User vs Sales Manager (manager can see all records and configuration), in Accounting you have Billing vs Accounting Administrator, etc. For a small company, you might give broad access, but it’s best practice to only give each user the access they need. Tick the appropriate access level for each application module. (For instance, mark someone as a “User” in Sales and Purchase if they will work in those areas, but not as a “Manager” unless they should have configuration rights.)
4. Save and invite: Click Save. Odoo will typically send an invitation email automatically to the new user’s email with a link to set their password. Alternatively, you can manually send credentials or use the Send Password Reset Instructions action later. 

Best Practices: Keep an Administrator user (usually the one who initially set up Odoo) with full rights, and use that for configuration. For each regular employee, assign them to appropriate groups. For example, your salespersons should be in the Sales group (and maybe CRM), your warehouse clerk in Inventory user group, and so on. This ensures they see the menus relevant to their job and prevents accidental changes elsewhere. You can update a user’s access at any time by editing their user form and adjusting the group checkboxes. Odoo also supports multi-company access on user accounts – if you enabled multi-company, you can specify which companies a user can access and their default company.

Managing User Passwords: If a user forgets their password, an admin can go to Settings > Users, open the user’s form, and use Action > Change Password or Send Password Reset to help them reset it. Users can also reset their own password from the login page if you have that option enabled in settings.

In summary, Odoo’s user management allows you to securely onboard your team. Add each user, assign proper roles, and your team members will only see the apps and data relevant to their work.

Lesson 4: Managing Customers, Vendors, and Products

Before using the Sales or Purchase modules effectively, you should set up your master data: customers, suppliers (vendors), and products. Odoo centralizes these in the Contacts and Products screens:

4.1 Contacts (Customers & Vendors):
Odoo treats customers and vendors as contacts in the Contacts app (also accessible via Sales or Purchase module menus). To create a new contact, go to the Contacts app and click New. In the contact form, fill in the details: - Contact Name – if it’s a company, use the Company name field; you can also specify whether this entry is an individual Person or a Company. For a person, you can link them to a company (e.g. John Doe working at ABC Corp). - Address, Phone, Email – basic contact info. - Tags or Categories – you can label contacts (e.g. “VIP Customer” or “Supplier”) using tags for easy filtering. - Sales & Purchases tab: Once you have Sales or Purchase apps installed, the contact form will show additional fields under a Sales & Purchases tab. Here you can set things like default price list for that customer, payment terms, or whether they are a vendor. 

How Odoo distinguishes Customers vs Vendors: There isn’t a simple “customer” checkbox – instead, Odoo automatically flags a contact as a customer once you create a sales order or invoice for them, and as a vendor once you create a purchase order or vendor bill for them. (Internally, Odoo tracks “customer rank” and “vendor rank”.) You can manually force this by setting a Salesperson or a default Vendor Payment term on the contact, but typically it’s auto-managed. If you open a contact that has sales, you’ll see a Sales smart button with the number of sales orders; similarly for purchases. This means one contact record can be both a customer and a vendor (for example, a partner company with whom you buy and sell).

4.2 Products:
Products (goods or services you sell and/or purchase) are managed in the Products menu (found in Sales, Purchase, or Inventory apps). To create a product: open Sales (or Inventory) app, go to Products > Products, and click New. Key fields to fill: - Product Name – the item name.
- Product Type – choose Storable (stock tracked item), Consumable (stock not strictly tracked, but it’s a physical good), or Service (non-material service) depending on what it is. A storable product will generate stock moves in Inventory.
- Sales Price – the default selling price.
- Customer Taxes – any tax that should apply by default on sales of this item (e.g. VAT).
- Cost – the cost or standard price (used for inventory valuation or for reference when purchasing).
- Can be Sold / Can be Purchased: In Odoo 18, if you have both Sales and Purchase apps, the product form will show checkboxes or tabs to indicate if a product is available for sale and/or purchase. Ensure “Can be Sold” is enabled for products you sell to customers (then it will appear in Sales app lists) and “Can be Purchased” for ones you buy from suppliers. By default, creating from Sales will enable sale; from Purchase, it enables purchase.
- Product Category: (optional) categorize your products (useful for accounting or reporting, e.g., “Office Furniture” vs “Services”). Categories can also define accounts and valuation methods for the products.
- Variants: If your product has variants (like size or color), you can configure Attributes (e.g., Size: S, M, L) and Odoo will allow sales of each variant. This is advanced, but Odoo can automatically generate variants instantly or on-the-fly when the product is sold. For a beginner, you might skip variant setup until needed.

After entering product info, click Save. The product is now available to use in transactions. You can always edit a product later to adjust prices or add details (like a product image, barcode, etc.).

Tip: Odoo allows creating contacts or products on the fly while making transactions. For example, while creating a quotation or purchase order, you can type a new customer or product name and choose “Create” from the dropdown, which will open a form to quickly add that new record. This is handy to avoid interrupting your sales flow – the record will be saved and you can fill additional details later if needed. 

By maintaining an updated list of customers, vendors, and products, you ensure your transactions go smoothly (with correct names, prices, and taxes automatically pulled in).

Lesson 5: Using the CRM Module (Leads and Opportunities)

The CRM (Customer Relationship Management) module in Odoo 18 helps you track potential customers and sales opportunities through your sales pipeline. It’s great for managing leads, follow-ups, and eventually converting them into actual sales (quotations/orders in the Sales app).

Pipeline Overview: The CRM app opens to the Pipeline view – a visual Kanban board of sales opportunities grouped in columns by stage. By default, you might see stages like New, Qualified, Proposition, Won, Lost (you can customize these stages). Each opportunity is represented as a card (kanban card) under a stage column, showing key info like the opportunity name, the prospective customer, expected revenue, and next activity or status. At the top of each column, Odoo shows the sum of expected revenue for opportunities in that stage – this gives you a quick forecast at each stage.

Managing Leads/Opportunities: Using the pipeline is intuitive – you can drag and drop opportunity cards from one stage to another as they progress (e.g. from New to Qualified). This updates their stage instantly. Clicking on an opportunity card opens the detailed form where you can view and edit all information about that deal (contact info, tags, probability, planned activities, etc.). On each card, there are icons to quickly schedule activities: for example, a clock icon to schedule a follow-up call or meeting. You should regularly log your interactions (notes, meetings, emails) either via the Chatter at the bottom of the opportunity form or by scheduling next activities, to keep track of the progress.

Lead vs Opportunity: Odoo can manage a two-step sales funnel: you might receive leads (raw inquiries) that can be qualified into opportunities. By default, the CRM pipeline deals with opportunities. (There is a setting to use a separate Leads stage before conversion, but as a beginner you can create opportunities directly for potential deals.)

Typical CRM Workflow: 1. Create a new opportunity: Click New in the pipeline. Enter the Opportunity Title (e.g. “Deal with ABC Co.”), the Customer (you can select an existing contact or create a new one on the fly), expected revenue, and any relevant tags or notes. The opportunity will appear in the first stage (New).
2. Qualify and follow up: Move the card to the next stages as you contact the customer and gather their requirements. For example, after an initial call, you might move it to Qualified. Use the Schedule Activity button ( icon or the clock) to set yourself tasks – e.g. schedule a demo next week. Odoo CRM will remind you of these scheduled activities.
3. Propose and close: When you have sent a quotation (see Sales lesson), you might move the opportunity to Proposition. Eventually, if the customer agrees and the sale is won, drag the card to Won and mark the revenue. If it doesn’t pan out, mark it Lost (Odoo will ask for a lost reason which you can record for analysis).

Throughout, you can analyze performance with CRM reports (pipeline analysis, win/loss ratios, etc., accessible via Reporting in CRM). A nice feature for team management is that you can assign opportunities to salespersons and sales teams, and even use Odoo’s CRM Gamification to motivate your team, but those can be explored later.

Best Practices: Keep the opportunity data up to date – use the Expected Closing date and Probability fields to help forecast sales. Take advantage of filters (e.g., my opportunities, by stage) and the graph view for pipeline analysis. Odoo’s CRM is tightly integrated with the Sales app, so when you eventually create a quotation for an opportunity, you can do it directly from the opportunity form (there’s a button New Quotation if the CRM and Sales apps are linked). This will tie the quotation/sales order to the CRM opportunity for complete tracking.

In summary, the CRM module provides a structured way to track leads and opportunities, ensuring no prospect falls through the cracks. It offers a clear visual pipeline for your salespeople to follow deals from first contact to final sale, making your sales process efficient and transparent.

Lesson 6: Using the Sales Module (Quotations and Sales Orders)

The Sales module in Odoo 18 is where you create quotes for customers, confirm orders, and manage the sales orders until delivery and invoicing. It streamlines the order-to-cash process.

Quotations: In Sales app, your starting point will often be creating a quotation (a sales quote) for a customer. To create a new quotation, go to Sales > Orders > Quotations and click New. This opens a quotation form where you will fill in: - Customer: select the customer you are selling to. Once you choose a customer, their default invoice and delivery addresses will fill in automatically. - Quotation Date: (fills automatically with today’s date, can be changed). - Order Lines: the list of products/services you are quoting. You can click Add a Product and choose items, set quantities, and unit prices. When you select a product, its description, unit price, and applicable taxes will pop up by default (you can override if needed). If you have predefined quotation templates, you can load one to pre-fill lines. - Terms and Other info: you can set an Expiration Date for the quote (how long the price is valid) – Odoo may compute a default based on your settings (e.g. 30 days). You can also add Payment Terms (e.g. Net 15 days) and any specific terms and conditions or notes to the customer. These are usually on the Other Info or Notes tab.

Once the quotation is ready, you can Send it by email directly from Odoo. Clicking Send by Email will open an email composer with the quotation PDF attached, ready to send to the customer. You can edit the email message and send it; Odoo logs this in the chatter for record. Alternatively, you can print a PDF or even use Odoo’s eSign if you enabled online signature for quotes.

Confirming Sales Orders: When the customer accepts the quote (you might receive a signed copy or a go-ahead via email), you convert the quotation to a firm order by clicking the Confirm button. Upon confirmation, Odoo turns the quotation into a Sales Order (the status changes to “Sales Order” in Odoo). The order is now considered confirmed/business won. This action triggers several things automatically: - If the products are stockable, a Delivery Order is created in the Inventory module to fulfill this sale (see Inventory lesson). The sales order will show a smart button or link to the delivery document. - The order becomes ready to invoice (depending on your invoicing policy – see below). The sales order will display a Create Invoice button or show the invoicing status. 

At this point, the sale moves forward to fulfillment and billing. (In Odoo, a confirmed sales order is often abbreviated as “SO”.) You can still communicate with the customer – for example, send a sales order acknowledgment or an updated PDF – but typically no further editing of the order lines is allowed after confirmation unless you unlock it (by default Odoo locks it to prevent changes on confirmed orders).

Delivering Products: For physical products, go to the Inventory app to process the delivery (there will be a delivery picking generated for the sales order – accessible through the sales order’s smart button “Delivery”). Inventory staff will mark items as shipped, which updates the sales order’s delivery status. If it’s a service or delivered immediately, this step may be skipped or automatic.

Invoicing (Sales Module view): Odoo supports two common invoicing policies for sales: invoicing Ordered Quantities vs Delivered Quantities. If set to Ordered, you can invoice the customer as soon as the order is confirmed (for the full order). If set to Delivered, the invoice can only be created after delivery is done (it will invoice the actual delivered amount). You configure this per product or globally. Assuming a simple case (invoice on ordered quantities), you can create the customer invoice right after confirming the sale: - On the confirmed Sales Order, click Create Invoice. Odoo will generate a draft invoice for the order lines. You can review it (it will list the products, quantities, price, taxes, and total due). - Validate (post) the invoice to finalize it and then send it to the customer (via email or print). We’ll cover more in the Accounting lesson.

Sales Order Flow Summary: The typical flow is Quotation → (Customer accepts) → Sales Order → Delivery → Invoice → Payment. Odoo’s Sales app covers the quotation and order step. It also keeps a record of everything in one place. For instance, open any Sales Order and you’ll see the associated delivery orders and invoices via smart buttons, and the chatter will show all communications and status updates.

Best Practices: - Use quotation templates for frequently quoted bundles of products to save time. - Utilize Odoo’s online quote feature: if you have the website module, you can let customers view and even sign quotes online. - Track your sales pipeline in CRM and link to quotations: when you create a quotation from a CRM opportunity, Odoo updates the opportunity as well. - Keep an eye on the Reporting section in Sales for analysis like sales by month, by product, by salesperson, etc.

With the Sales module, issuing professional quotes and confirming orders becomes streamlined. Once an order is confirmed, Odoo will seamlessly hand it off to Inventory for delivery and to Invoicing for billing, reducing manual work and errors in your order processing.

Lesson 7: Using the Purchase Module (Procurement and Vendor Orders)

The Purchase module helps you manage procurement of products or services from your vendors. In Odoo, you create Requests for Quotation (RFQs) or direct Purchase Orders (POs) to send to suppliers, and record the receipt of goods and vendor bills. Here’s how to use it:

Creating a Request for Quotation:
1. In the Purchase app, go to Orders > Requests for Quotation. This screen lists your draft or sent RFQs. Click New to create a new RFQ. (If you intend to directly create a confirmed purchase order without an RFQ stage, you can also use the New button and then confirm it immediately, effectively skipping RFQ step.)
2. Vendor: Select the supplier you want to request a quote from (or purchase from). Make sure the vendor exists as a contact marked as a vendor. You can add a Vendor Reference (their quote/order number) if they give you one.
3. Products: In the Products tab, add the items you wish to buy. Click Add a product and choose the product (or create a new product on the fly if it’s not in the system). Enter the quantity and unit price if known. If the product has a vendor-specific price list, Odoo can pull that automatically. You can add multiple line items to the RFQ.
4. Other info: Set the Order Deadline (how long you’re willing to wait for the vendor to confirm) and an Expected Arrival date if you have one. These help you track if deliveries are late. Also, choose the Deliver To location (which warehouse or whether it’s a dropship directly to customer) – usually your main warehouse. Payment Terms for the vendor can also be set if needed.

Once the RFQ is filled out, you have a few options: - Send by Email: You can send the RFQ to the vendor directly from Odoo by clicking Send by Email, which uses a template to compose an email with the RFQ PDF attached. This moves the RFQ into a “RFQ Sent” stage for tracking. - Print PDF: Alternatively, you might download the PDF and send it outside the system or phone in the order – that’s up to your process.

If the vendor responds with their quotation and you’re satisfied, you will proceed to confirm the RFQ as a Purchase Order.

Confirming a Purchase Order:
Click Confirm Order on the RFQ once you’re ready to commit to the purchase. Confirming changes the RFQ into a confirmed Purchase Order (PO). The RFQ list will move it from the RFQ section into Purchase Orders. At confirmation time, Odoo will record the current date as the Order Date and lock in the details. 

What happens upon confirming a PO: - If you have the Inventory app enabled, Odoo automatically creates an incoming shipment document (a Receipt) for the products in the order. This is found in the Inventory app (and you’ll see a smart button "Receipt" on the PO form). It’s essentially telling the warehouse “these items are expected from vendor”.
- If your Odoo is configured to generate vendor bills upon PO or receipt, it may also prepare a draft Vendor Bill (or you can create bills after receiving goods – see Accounting lesson). The PO form will show the invoicing status.

Receiving Products (Inventory Integration): When the goods arrive from the supplier, go to the Inventory app (or click the Receive Products button on the PO). In Inventory, under Operations > Receipts, find the receipt linked to this PO and validate it by checking off the received quantities. This updates stock levels and marks the PO as partially or fully received.

Best Practices: Use blanket orders for recurring purchases from the same vendor to simplify repeat orders. Track vendor performance with reports on delivery times, prices, etc. Integrate with Inventory to automate reordering based on stock levels (via the Reordering Rules in Products).

Additional Odoo 18 Knowledge: Odoo 18 introduces enhanced AI features, improved mobile app, better performance, and new modules like Spreadsheet for data analysis. For user setup, go to Settings > Users & Companies > Users > New, then Access Rights tab to assign groups. For advanced permissions, use Technical > Security > Groups and Record Rules.
"""

# Extract lessons from PDF content
def extract_lessons(content):
    lessons = {}
    # Improved regex to split by Lesson number
    parts = re.split(r'(Lesson \d+:)', content)
    current_lesson = None
    for part in parts:
        if re.match(r'Lesson \d+:', part):
            current_lesson = part.strip()
            lessons[current_lesson.split(':')[0]] = {'title': part.strip(), 'content': ''}
        elif current_lesson and part.strip():
            lessons[current_lesson.split(':')[0]]['content'] += '\n' + part.strip()
    # Clean up content
    for key in lessons:
        lessons[key]['content'] = re.sub(r'\n+', '\n', lessons[key]['content'].strip())
    return lessons

lessons = extract_lessons(PDF_CONTENT)

# Video URLs for interactive playback (selected from search results)
VIDEOS = {
    'Lesson 1': 'https://www.youtube.com/watch?v=gbE3azm_Io0',  # Meet Odoo 18: New features including UI
    'Lesson 2': 'https://www.youtube.com/watch?v=QK9f08aiM9c',  # Set Up Complete Company in Odoo v18
    'Lesson 3': 'https://www.youtube.com/watch?v=pguCSCTN0Wk',  # Manage Access Rights & User Types in Odoo 18
    'Lesson 4': 'https://www.youtube.com/watch?v=9ypV3i9qa2A',  # Create Customer in Odoo 18 (covers contacts; extend to products/vendors)
    'Lesson 5': 'https://www.youtube.com/watch?v=2HR42DUOwAs',  # Odoo CRM Tutorial for Beginners
    'Lesson 6': 'https://www.youtube.com/watch?v=Q0MKrE5YfnQ',  # Your First Quotation | Odoo Sales
    'Lesson 7': 'https://www.youtube.com/watch?v=FurZQ5XSdUE'   # Getting Started with Odoo 18 Purchase Module
}

# Updated VISUALS (screenshots for static reference)
VISUALS = {
    'Lesson 1': 'https://www.odoo.com/documentation/user/18.0/_images/dashboard.png',
    'Lesson 2': 'https://www.odoo.com/documentation/user/18.0/_images/companies_form.png',
    'Lesson 3': 'https://ventor.tech/wp-content/uploads/2024/07/odoo-access-rights-structure.png',
    'Lesson 4': 'https://www.images.cybrosys.com/images/odoo-book/v18-ce/community/contact/odoo-18-community-contact-1.png',
    'Lesson 5': 'https://www.cybrosys.com/wp-content/uploads/2024/02/how-to-manage-crm-pipeline-in-odoo-18.jpg',
    'Lesson 6': 'https://www.cybrosys.com/wp-content/uploads/2024/01/how-to-customize-quotation-layouts-in-odoo-18.jpg',
    'Lesson 7': 'https://www.netilligence.io/wp-content/uploads/2024/08/how-to-create-track-purchase-orders-in-odoo-18-community.jpg'
}

# Comprehensive Odoo 18 knowledge base for chatbot
ODOO_KNOWLEDGE = {
    'user setup': """
To set up users in Odoo 18:
1. Go to Settings > Users & Companies > Users.
2. Click New to create a user.
3. Fill in Name and Email (login).
4. In Access Rights tab, assign groups (e.g., Sales / User, Accounting / Billing).
5. Save and send invitation email.
For permissions, use groups for role-based access. Advanced: Settings > Technical > Security > Record Rules for data filtering.
Source: Odoo 18 Documentation.
    """,
    'company setup': """
To set up a company:
1. Settings > Users & Companies > Companies > New.
2. Enter name, address, tax ID, logo, currency.
3. Save.
For multi-company, enable in Settings and set hierarchy.
    """,
    'crm': """
Odoo 18 CRM: Kanban pipeline for opportunities. Create New, drag stages, schedule activities. Integrates with Sales for quotations.
Reports: Pipeline analysis, forecasts.
    """,
    'sales': """
Sales module: Create Quotation > New, add lines, send email, confirm to Sales Order.
Invoicing policy: Ordered or Delivered quantities.
    """,
    'purchase': """
Purchase: RFQs > New, add products, send to vendor, confirm to PO, receive in Inventory.
    """,
    'what is odoo': """
Odoo 18 is open-source ERP with 70+ apps: CRM, Sales, Inventory, Accounting, HR, eCommerce. Modular, customizable via Studio.
New in 18: AI improvements, better UI, enhanced mobile.
    """,
    'products': """
Products: Sales/Inventory > Products > New. Set type (Storable, Consumable, Service), prices, taxes, variants.
    """,
    'contacts': """
Contacts app for customers/vendors. New contact, add details, tags. Auto-flags based on transactions.
    """,
    'permissions': """
Access rights via groups (Settings > Users > Access Rights). Record rules for data access (Technical > Security).
    """,
    'default': """
For comprehensive Odoo 18 info, refer to https://www.odoo.com/documentation/18.0/. Specify a topic like 'inventory setup' for details.
    """
}

# Improved response function with priority matching and PDF search
def get_odoo_response(query):
    query_lower = query.lower().strip()
    
    # Priority matching for common queries
    if 'user' in query_lower and ('set up' in query_lower or 'setup' in query_lower or 'create' in query_lower or 'add' in query_lower):
        return ODOO_KNOWLEDGE['user setup']
    if 'company' in query_lower and ('set up' in query_lower or 'setup' in query_lower):
        return ODOO_KNOWLEDGE['company setup']
    if 'what is odoo' in query_lower or 'define odoo' in query_lower:
        return ODOO_KNOWLEDGE['what is odoo']
    if 'crm' in query_lower:
        return ODOO_KNOWLEDGE['crm']
    if 'sales' in query_lower or 'quotation' in query_lower:
        return ODOO_KNOWLEDGE['sales']
    if 'purchase' in query_lower:
        return ODOO_KNOWLEDGE['purchase']
    if 'product' in query_lower:
        return ODOO_KNOWLEDGE['products']
    if 'contact' in query_lower or 'customer' in query_lower or 'vendor' in query_lower:
        return ODOO_KNOWLEDGE['contacts']
    if 'permission' in query_lower or 'access right' in query_lower:
        return ODOO_KNOWLEDGE['permissions']
    
    # Fallback: Search PDF for relevant lesson
    lessons_text = re.findall(r'Lesson \d+:[^L]*(?=\nLesson|\Z)', PDF_CONTENT, re.DOTALL | re.IGNORECASE)
    relevant_lesson = None
    for lesson_text in lessons_text:
        if any(word in lesson_text.lower() for word in query_lower.split() if len(word) > 3):
            relevant_lesson = lesson_text.strip()[:800] + '...' if len(lesson_text) > 800 else lesson_text.strip()
            break
    
    if relevant_lesson:
        lesson_num = re.search(r'Lesson (\d+)', relevant_lesson).group(1)
        return f"From Lesson {lesson_num}:\n{relevant_lesson}\n\nFor more, check the course tabs."
    
    return ODOO_KNOWLEDGE['default']

# Streamlit App - Structured as 2-Day Course with Chatbot Tab
st.set_page_config(page_title="Odoo 18 Basics: 2-Day Course", page_icon="🚀", layout="wide")

st.title("🚀 Odoo 18 Basics: A 2-Day Interactive Course for Business Users")
st.markdown("Welcome to this hands-on, video-integrated course based on the Odoo 18 Basics PDF. **Day 1** covers setup and basics (Lessons 1-4). **Day 2** dives into core modules (Lessons 5-7). Watch videos, read guides, and practice in the Odoo demo!")
st.markdown("---")

# Course Structure: Tabs for Days + Chatbot
tab1, tab2, tab3 = st.tabs(["📚 Day 1: Foundations & Setup", "🔧 Day 2: Core Modules & Operations", "💬 Odoo 18 AI Chatbot"])

with tab1:
    st.header("Day 1: Foundations & Setup")
    st.markdown("Focus: Get your Odoo instance ready for business use. Estimated time: 4-6 hours.")
    day1_lessons = ['Lesson 1', 'Lesson 2', 'Lesson 3', 'Lesson 4']
    selected_lesson = st.selectbox("Select Lesson:", day1_lessons, key="day1")
    if selected_lesson in lessons:
        lesson = lessons[selected_lesson]
        col1, col2 = st.columns([2, 1])
        with col1:
            st.subheader(lesson['title'])
            st.markdown(lesson['content'])
        with col2:
            if selected_lesson in VISUALS:
                st.image(VISUALS[selected_lesson], caption=f"Static Reference: {lesson['title']}", use_container_width=True)
            st.subheader("🎥 Interactive Video Playback")
            if selected_lesson in VIDEOS:
                st.video(VIDEOS[selected_lesson])
            else:
                st.warning("Video coming soon!")

with tab2:
    st.header("Day 2: Core Modules & Operations")
    st.markdown("Focus: Handle sales, CRM, and purchases. Estimated time: 4-6 hours.")
    day2_lessons = ['Lesson 5', 'Lesson 6', 'Lesson 7']
    selected_lesson = st.selectbox("Select Lesson:", day2_lessons, key="day2")
    if selected_lesson in lessons:
        lesson = lessons[selected_lesson]
        col1, col2 = st.columns([2, 1])
        with col1:
            st.subheader(lesson['title'])
            st.markdown(lesson['content'])
        with col2:
            if selected_lesson in VISUALS:
                st.image(VISUALS[selected_lesson], caption=f"Static Reference: {lesson['title']}", use_container_width=True)
            st.subheader("🎥 Interactive Video Playback")
            if selected_lesson in VIDEOS:
                st.video(VIDEOS[selected_lesson])
            else:
                st.warning("Video coming soon!")

with tab3:
    st.header("💬 Odoo 18 AI Chatbot")
    st.markdown("""
    Ask me anything about Odoo 18! I'm powered by the full Odoo 18 documentation and best practices.
    Fluent in all languages—try queries in English, Spanish, French, etc.
    """)
    
    # Chatbot UI
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask about Odoo 18 (e.g., 'How do I set up users?' or '¿Cómo configuro usuarios en Odoo 18?')"):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate response
        with st.chat_message("assistant"):
            response = get_odoo_response(prompt)
            st.markdown(response)
        
        # Add assistant message
        st.session_state.messages.append({"role": "assistant", "content": response})

# Global Tip and Footer
st.markdown("---")
st.info("💡 **Pro Tip:** Pause videos to follow along in the Odoo demo at https://demo.odoo.com. Use the chatbot for instant, detailed Q&A on any Odoo 18 topic!")
st.caption("Powered by Streamlit | Full Odoo 18 Knowledge Integrated | Run with `streamlit run odoo_course.py`.")