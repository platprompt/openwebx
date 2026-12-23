# CMS handoff guide

Give the receiving agent delivery.zip and tell it to read CMS-INTEGRATION.md. Use --cms to select the target, and --native to require editable fields. These options tailor the instructions. The receiving agent implements the integration.

## Choose a delivery

**One self-contained section**. Start with body.html, style.css scoped to .owx-page and optional script.js. Inline images as data URLs. Use reviewed content only. The exporter checks a limited set of boundaries and does not sanitize arbitrary JavaScript. This mode writes index.html plus CMS snippets containing the section itself.

**An entire static site**. Supply only reviewed public files, including index.html. Pass --site-url with the HTTPS directory where you will serve this exact build. Copy the *contents* of site/ there, preserving folders and case. Verify the URL in embed/site-url.txt before installing a wrapper. This mode writes the same platform templates with an iframe and a direct link. It does not upload anything. If you keep the example URL your CMS will show the example hosted by PlatPrompt. For an independent site use your own host, update canonical and social metadata, links and licenses first and regenerate the pack. For testing, run a local static server inside site/ and check all routes separately.

**Native CMS pages**. Use the editable source to rebuild each template in the destination editor. Map headings and body copy to CMS fields, repeated cards to collections, image sources to library IDs and internal links to published slugs. Bind search, cart, login, forms and payments to approved native services. The exporter does not create native records, populate a catalog, authorize transactions or convert arbitrary layouts to individual editable widgets.

## Install on a staging copy

Unzip delivery.zip first. Choose one path per page. Save the previous template before any change. The outer archive is never a theme installer.

| Destination | What to do |
| --- | --- |
| [WordPress classic theme](https://developer.wordpress.org/themes/classic-themes/basics/template-files/) | In Appearance, Themes, Add New, Upload Theme, select only wordpress/openwebx-page.zip. Preview on a test site. Activation replaces the active theme. Confirm the front page, existing post navigation and footer. |
| [WordPress page](https://developer.wordpress.org/themes/classic-themes/templates/page-template-files/) | Copy wordpress/page-openwebx.php to the active classic child theme. Edit a page, select the OpenWebX template and preview. The template shows the export instead of editor content. For a block theme, use the block path below. |
| [WordPress block editor](https://developer.wordpress.org/block-editor/reference-guides/core-blocks/core-blocks-widgets/core-block-html/) | Paste wordpress/custom-html.txt into the page Code editor, or paste embed/fragment.html alone into a Custom HTML block. Check the saved front end for removed scripts. |
| [Elementor](https://elementor.com/help/html-widget/) | In the template library try importing elementor/page.json, then insert into a test page. It contains one HTML widget. Alternatively add an HTML widget and paste elementor/html-widget.html. Do one or the other. |
| [Avada Fusion](https://avada.com/documentation/code-block-element/) | Add a Code Block element to a full-width container. Paste avada/fusion-code-block.html, save and preview on the front end. |
| [Divi](https://help.elegantthemes.com/en/articles/8608209-the-divi-code-module) | Add a Code module, paste embed/fragment.html and preview outside the builder. |
| [Shopify](https://shopify.dev/docs/storefronts/themes/architecture/sections) | Duplicate the theme. Add shopify/sections/openwebx.liquid as sections/openwebx.liquid in that copy. In Customize choose a compatible template, Add section, OpenWebX. For a store, bind actual product, variant and cart data before accepting orders. |
| [Webflow](https://help.webflow.com/hc/en-us/articles/33961332238611-Custom-code-embed) | Insert a Code Embed and paste webflow/code-embed.html. If the pack contains SPLIT-REQUIRED.txt, split the section at component boundaries or use hosted mode. |
| [Wix Studio](https://support.wix.com/en/article/studio-editor-adding-an-html-iframe-element) | Add an HTML iframe. For a whole site use its HTTPS URL directly. For a fragment paste embed/fragment.html as code. Set heights at each breakpoint. |
| [Squarespace](https://support.squarespace.com/hc/en-us/articles/206543167-Add-custom-code-to-a-page-with-code-blocks) | Add a Code block in HTML mode and paste embed/fragment.html if permitted by the plan. Check the signed-out page. |
| [Framer](https://www.framer.com/help/articles/how-to-add-an-iframe-or-embed-script/) | Insert Embed. Set URL from embed/site-url.txt for a hosted site or paste the fragment into HTML mode. Set responsive dimensions. |
| [Ghost](https://ghost.org/help/cards/) | Add an HTML card to a draft page and paste the fragment. Test the web version. Use a direct link for email. |
| [Joomla](https://docs.joomla.org/Help4.x%3AMenu_Item%3A_Iframe_Wrapper) | Add an Iframe Wrapper menu item and set the hosted site URL. Test the menu and resizing. |
| Drupal | In a test layout use a custom block with an approved text format that supports the required markup. If the format strips tags use a site-approved template or a direct link. |
| [Adobe Commerce / Magento](https://experienceleague.adobe.com/en/docs/commerce-admin/page-builder/elements/html-code) | On a test CMS page add the Page Builder HTML Code element. Paste the approved fragment. Rebuild product and checkout actions with native commerce components. |
| WooCommerce | Insert the layout via WordPress, replace sample prices, product actions and checkout with actual WooCommerce blocks or templates, then test an isolated sandbox order. |
| Other CMS | Use embed/fragment.html only where custom HTML is allowed. Otherwise link to the deployed website or build a native template. |

## Acceptance before release

1. Confirm brand, media licenses, language, URLs, privacy and approvals. Remove all fictional data from production. Host only a reviewed site on a separate trusted origin when embedding code.
2. Open the hosted URL directly. Check media and nested routes. If framing is blocked by either host, use the direct link or a native integration. Do not disable security policies to force a preview.
3. Test as a signed-out visitor on a phone and desktop. Check focus, scrolling inside the frame, layout, forms, persistence, back, reload, failures and success. Third-party storage may be restricted.
4. For search pages publish native or statically rendered HTML at the intended public URLs. An iframe does not transfer its content to the host page. Recheck canonical, language, title, description, internal links, sitemap and indexing rules. Exclude personal and checkout states.
5. Record target version, tested URL, browser, evidence and known gaps. If a check fails remove the block or restore the saved template. Files generated locally are not evidence of a successful platform import.

## Map pages to a native editor

1. In whole-site mode open `cms/pages.json` alongside `site/`. Copy the map and assign a destinationTemplate to each document. It lists static metadata, links, image references and form counts. Add any views generated by JavaScript, CSS backgrounds and application states manually. This worksheet is not an import format.
2. For a flower shop, turn shared navigation and footer into global components. Map the collection to a product listing and bind a single product template to many records. Upload images, keep meaningful alt text, remap links and connect prices, inventory and variants to the store.
3. For per-field editing, rebuild headings, images and buttons as separate widgets in Elementor, use containers, columns and elements in Avada or define section settings in Shopify. Route purchases through the store's own checkout.
4. Check each page against its source title, heading, description, robots directive and intended canonical URL. Recheck forms and payment in test mode, including cancellations and retries. Save the original templates for rollback.
