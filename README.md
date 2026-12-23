# OpenWebX

**Build websites, web apps and interactive 3D experiences with Claude Code or Codex.**

[Explore 80 live demos →](https://platprompt.github.io/openwebx/) · [Install](#install) · [Start from a brief](#start-from-a-brief) · [Export a website](#export-a-website) · [AI handoff](#cms-integration-prompt)

Each build prompt starts with core pages, business-specific views and owner inputs. Every example includes a local favicon and a visitor guide with About, FAQ, Contact, Privacy and Terms. Contact downloads a draft. Replace preview policies and approve live destinations before publishing your own site.

Pick an example to try its main flow, open its English build specification or inspect the source. Each demo runs in the browser. Sample orders, bookings and accounts are fictional.

[Page and interaction audit](DEMO-AUDIT.md) lists the tested journeys and limits for each demo. [Photography credits](PHOTOGRAPHY.md)

## Project gallery

Choose **Read prompt** under any preview to open its [PlatPrompt project page](https://platprompt.github.io/work/vanta/?lang=en#prompt). The same controls are available [in Thai](https://platprompt.github.io/work/vanta/?lang=th#prompt).

1. **Start from** defaults to **Build specification**. Change the brand, pages and features freely. No demo download is required. Choose **Original source files** to start from the revision pinned on that project page and [verify the copied files](#start-from-a-demo).
2. Under **Copy as**, keep **Plain text** for any assistant. With [OpenWebX installed](#install), select **Codex · Web Studio** or **Claude Code · Web Studio** to add `$web-studio --full` or `/openwebx:web-studio --full` respectively.
3. Choose **Copy prompt**. Only the displayed instructions and your selected command are copied. Model suggestions and notes stay on the page.

**TXT** opens the English specification directly. Its seven sections cover the product, visual composition, screen map, functional requirements, interaction and recovery, delivery and acceptance checks. **Source** opens the implementation.

**Suggested settings** · Model **GPT-6.3 Astra** · Effort **High**

These settings are recommendations. The specifications describe the current demos. We have not independently regenerated all 80 with AI. A new build can vary with the model, version and effort. Test the result on desktop and mobile.

[Motion design](#motion-design) · [Automotive](#automotive) · [Motorsport](#motorsport) · [Water activities](#water-activities) · [Electronics](#electronics) · [Fresh food](#fresh-food) · [Events](#events) · [Fashion](#fashion) · [AI applications](#ai-applications) · [Portfolios](#portfolios)<br>
[Editorial publishing](#editorial-publishing) · [Online stores](#online-stores) · [Agriculture](#agriculture) · [SaaS](#saas) · [Dashboards](#dashboards) · [Web utilities](#web-utilities)<br>
[Finance](#finance) · [Home services](#home-services) · [Healthcare](#healthcare) · [Directories](#directories) · [Real estate](#real-estate) · [Travel](#travel)<br>
[Education](#education) · [Fitness](#fitness) · [Restaurants](#restaurants) · [Beauty](#beauty) · [Architecture](#architecture) · [Construction](#construction)<br>
[Manufacturing](#manufacturing) · [Legal services](#legal-services) · [Insurance](#insurance) · [Logistics](#logistics) · [News](#news) · [Recruitment](#recruitment)<br>
[Marketplace](#marketplace) · [Nonprofit](#nonprofit)

### Motion design

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/zestpop/"><img src="docs/previews/zestpop-5d3fb00a7edc.jpg" width="600" alt="Zestpop · Fruit soda shop"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/knotroom/"><img src="docs/previews/knotroom-2b355c45e654.jpg" width="600" alt="Knotroom · Interactive 3D gallery"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Zestpop</strong> · Fruit soda shop<br>Switch flavors, build a mixed six-pack and check out in a motion-led soda shop.</td>
<td width="50%" valign="top"><strong>Knotroom</strong> · Interactive 3D gallery<br>Explore a gallery of kinetic sculptures. Drag to turn each piece and experiment with changes in its form.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/zestpop/">Live demo →</a> · <a href="https://platprompt.github.io/work/zestpop/#prompt">Read prompt</a> · <a href="docs/prompts/zestpop.txt">TXT</a> · <a href="docs/demos/zestpop/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/knotroom/">Live demo →</a> · <a href="https://platprompt.github.io/work/knotroom/#prompt">Read prompt</a> · <a href="docs/prompts/knotroom.txt">TXT</a> · <a href="docs/demos/knotroom/">Source</a></td>
</tr>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/facet/"><img src="docs/previews/facet-b80885e29709.jpg" width="600" alt="Facet · Phone teardown"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/rill/"><img src="docs/previews/rill-a8f7285e212a.jpg" width="600" alt="Rill · Mineral water studio"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Facet</strong> · Phone teardown<br>Explore a phone in layers, configure a model and try a demo checkout.</td>
<td width="50%" valign="top"><strong>Rill</strong> · Mineral water studio<br>Make a splash, compare still and sparkling water and build a delivery crate.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/facet/">Live demo →</a> · <a href="https://platprompt.github.io/work/facet/#prompt">Read prompt</a> · <a href="docs/prompts/facet.txt">TXT</a> · <a href="docs/demos/facet/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/rill/">Live demo →</a> · <a href="https://platprompt.github.io/work/rill/#prompt">Read prompt</a> · <a href="docs/prompts/rill.txt">TXT</a> · <a href="docs/demos/rill/">Source</a></td>
</tr>
</table>

### Automotive

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/volta/"><img src="docs/previews/volta-c5e7d3c67a5e.jpg" width="600" alt="Volta · Electric car configurator"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/apex/"><img src="docs/previews/apex-fbf063711a30.jpg" width="600" alt="Apex · Motorcycle workshop"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Volta</strong> · Electric car configurator<br>Rotate a 3D car, compare drivetrains and edit a saved configuration.</td>
<td width="50%" valign="top"><strong>Apex</strong> · Motorcycle workshop<br>Select a bike service, add workshop options and book a time.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/volta/">Live demo →</a> · <a href="https://platprompt.github.io/work/volta/#prompt">Read prompt</a> · <a href="docs/prompts/volta.txt">TXT</a> · <a href="docs/demos/volta/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/apex/">Live demo →</a> · <a href="https://platprompt.github.io/work/apex/#prompt">Read prompt</a> · <a href="docs/prompts/apex.txt">TXT</a> · <a href="docs/demos/apex/">Source</a></td>
</tr>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/arvell/"><img src="docs/previews/arvell-2e38a889d629.jpg" width="600" alt="Arvell · Electric vehicle showroom"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/mileway/"><img src="docs/previews/mileway-2c374707df5a.jpg" width="600" alt="Mileway · Car rental"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Arvell</strong> · Electric vehicle showroom<br>Compare trims, configure an electric car and plan a test drive.</td>
<td width="50%" valign="top"><strong>Mileway</strong> · Car rental<br>Choose a car for your dates, review extras and manage a rental.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/arvell/">Live demo →</a> · <a href="https://platprompt.github.io/work/arvell/#prompt">Read prompt</a> · <a href="docs/prompts/arvell.txt">TXT</a> · <a href="docs/demos/arvell/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/mileway/">Live demo →</a> · <a href="https://platprompt.github.io/work/mileway/#prompt">Read prompt</a> · <a href="docs/prompts/mileway.txt">TXT</a> · <a href="docs/demos/mileway/">Source</a></td>
</tr>
</table>

### Motorsport

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/vanta/"><img src="docs/previews/vanta-e6eadf49a557.jpg" width="600" alt="Vanta · Race car engineering"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/radial/"><img src="docs/previews/radial-10b6d38fd5a2.jpg" width="600" alt="Radial · Performance wheels"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Vanta</strong> · Race car engineering<br>Rotate an open-wheel racer, separate its assemblies and save a track build.</td>
<td width="50%" valign="top"><strong>Radial</strong> · Performance wheels<br>Inspect a wheel in layers, compare finishes and request a sample fitment.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/vanta/">Live demo →</a> · <a href="https://platprompt.github.io/work/vanta/#prompt">Read prompt</a> · <a href="docs/prompts/vanta.txt">TXT</a> · <a href="docs/demos/vanta/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/radial/">Live demo →</a> · <a href="https://platprompt.github.io/work/radial/#prompt">Read prompt</a> · <a href="docs/prompts/radial.txt">TXT</a> · <a href="docs/demos/radial/">Source</a></td>
</tr>
</table>

### Water activities

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/skerry/"><img src="docs/previews/skerry-4221b269c74f.jpg" width="600" alt="Skerry · Yacht charter"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/driftline/"><img src="docs/previews/driftline-d0c0c8180613.jpg" width="600" alt="Driftline · Fly fishing guides"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Skerry</strong> · Yacht charter<br>Tour the fleet and plan a private sailing trip with your group.</td>
<td width="50%" valign="top"><strong>Driftline</strong> · Fly fishing guides<br>Pick a stretch of river, meet a guide and book a day on the water.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/skerry/">Live demo →</a> · <a href="https://platprompt.github.io/work/skerry/#prompt">Read prompt</a> · <a href="docs/prompts/skerry.txt">TXT</a> · <a href="docs/demos/skerry/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/driftline/">Live demo →</a> · <a href="https://platprompt.github.io/work/driftline/#prompt">Read prompt</a> · <a href="docs/prompts/driftline.txt">TXT</a> · <a href="docs/demos/driftline/">Source</a></td>
</tr>
</table>

### Electronics

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/iris/"><img src="docs/previews/iris-6cf5cb19ec7b.jpg" width="600" alt="Iris · Camera shop"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/silica/"><img src="docs/previews/silica-f9fa7a1c1319.jpg" width="600" alt="Silica · Computer hardware comparison"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Iris</strong> · Camera shop<br>Compare cameras, check lens compatibility and assemble your kit.</td>
<td width="50%" valign="top"><strong>Silica</strong> · Computer hardware comparison<br>Compare graphics cards and processors side by side with a shareable result.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/iris/">Live demo →</a> · <a href="https://platprompt.github.io/work/iris/#prompt">Read prompt</a> · <a href="docs/prompts/iris.txt">TXT</a> · <a href="docs/demos/iris/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/silica/">Live demo →</a> · <a href="https://platprompt.github.io/work/silica/#prompt">Read prompt</a> · <a href="docs/prompts/silica.txt">TXT</a> · <a href="docs/demos/silica/">Source</a></td>
</tr>
</table>

### Fresh food

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/cleaver/"><img src="docs/previews/cleaver-e17a3a43c8e1.jpg" width="600" alt="Cleaver · Butcher shop"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/rind/"><img src="docs/previews/rind-663b64a01555.jpg" width="600" alt="Rind · Artisan cheese counter"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Cleaver</strong> · Butcher shop<br>Choose a cut, adjust steak thickness and review your order.</td>
<td width="50%" valign="top"><strong>Rind</strong> · Artisan cheese counter<br>Build a tasting box by milk and texture, then reserve a collection slot.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/cleaver/">Live demo →</a> · <a href="https://platprompt.github.io/work/cleaver/#prompt">Read prompt</a> · <a href="docs/prompts/cleaver.txt">TXT</a> · <a href="docs/demos/cleaver/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/rind/">Live demo →</a> · <a href="https://platprompt.github.io/work/rind/#prompt">Read prompt</a> · <a href="docs/prompts/rind.txt">TXT</a> · <a href="docs/demos/rind/">Source</a></td>
</tr>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/shoal/"><img src="docs/previews/shoal-81c2dad57f7d.jpg" width="600" alt="Shoal · Fresh fish market"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/brine/"><img src="docs/previews/brine-c52043f075fa.jpg" width="600" alt="Brine · Seafood delivery"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Shoal</strong> · Fresh fish market<br>Order fish by weight and choose how the fishmonger prepares it.</td>
<td width="50%" valign="top"><strong>Brine</strong> · Seafood delivery<br>Mix a shellfish box, review delivery and manage the sample order.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/shoal/">Live demo →</a> · <a href="https://platprompt.github.io/work/shoal/#prompt">Read prompt</a> · <a href="docs/prompts/shoal.txt">TXT</a> · <a href="docs/demos/shoal/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/brine/">Live demo →</a> · <a href="https://platprompt.github.io/work/brine/#prompt">Read prompt</a> · <a href="docs/prompts/brine.txt">TXT</a> · <a href="docs/demos/brine/">Source</a></td>
</tr>
</table>

### Events

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/reverie/"><img src="docs/previews/reverie-2f78c4ec03a6.jpg" width="600" alt="Reverie · Music festival"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/prism/"><img src="docs/previews/prism-7c35eaa5538f.jpg" width="600" alt="Prism · Design conference"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Reverie</strong> · Music festival<br>Explore the lineup and plan a festival visit.</td>
<td width="50%" valign="top"><strong>Prism</strong> · Design conference<br>Explore talks, plan a day and reserve a sample conference pass.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/reverie/">Live demo →</a> · <a href="https://platprompt.github.io/work/reverie/#prompt">Read prompt</a> · <a href="docs/prompts/reverie.txt">TXT</a> · <a href="docs/demos/reverie/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/prism/">Live demo →</a> · <a href="https://platprompt.github.io/work/prism/#prompt">Read prompt</a> · <a href="docs/prompts/prism.txt">TXT</a> · <a href="docs/demos/prism/">Source</a></td>
</tr>
</table>

### Fashion

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/selvedge/"><img src="docs/previews/selvedge-a84b8eb964a5.jpg" width="600" alt="Selvedge · Fashion store"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/pleat/"><img src="docs/previews/pleat-3d8c3c5e303a.jpg" width="600" alt="Pleat · Silk scarf shop"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Selvedge</strong> · Fashion store<br>Choose a size, try a seasonal look and manage a sample order.</td>
<td width="50%" valign="top"><strong>Pleat</strong> · Silk scarf shop<br>Compare original silk prints, choose a size and manage a sample order.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/selvedge/">Live demo →</a> · <a href="https://platprompt.github.io/work/selvedge/#prompt">Read prompt</a> · <a href="docs/prompts/selvedge.txt">TXT</a> · <a href="docs/demos/selvedge/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/pleat/">Live demo →</a> · <a href="https://platprompt.github.io/work/pleat/#prompt">Read prompt</a> · <a href="docs/prompts/pleat.txt">TXT</a> · <a href="docs/demos/pleat/">Source</a></td>
</tr>
</table>

### AI applications

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/margin/"><img src="docs/previews/margin-7a760c2a9d10.jpg" width="600" alt="Margin · AI writing workspace"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/echo/"><img src="docs/previews/echo-445dcbfffc5b.jpg" width="600" alt="Echo · Transcript assistant"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Margin</strong> · AI writing workspace<br>Turn notes into an outline, compare edits and export a draft in an offline simulation.</td>
<td width="50%" valign="top"><strong>Echo</strong> · Transcript assistant<br>Review a sample recording, jump to decisions and export an edited recap.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/margin/">Live demo →</a> · <a href="https://platprompt.github.io/work/margin/#prompt">Read prompt</a> · <a href="docs/prompts/margin.txt">TXT</a> · <a href="docs/demos/margin/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/echo/">Live demo →</a> · <a href="https://platprompt.github.io/work/echo/#prompt">Read prompt</a> · <a href="docs/prompts/echo.txt">TXT</a> · <a href="docs/demos/echo/">Source</a></td>
</tr>
</table>

### Portfolios

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/offset/"><img src="docs/previews/offset-b3290a2da10e.jpg" width="600" alt="Offset · Design studio portfolio"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/still/"><img src="docs/previews/still-ebeff9436ced.jpg" width="600" alt="Still · Landscape photography portfolio"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Offset</strong> · Design studio portfolio<br>Filter design projects, read case studies and download a tailored project brief.</td>
<td width="50%" valign="top"><strong>Still</strong> · Landscape photography portfolio<br>Explore photo series, shortlist images and download a creative brief.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/offset/">Live demo →</a> · <a href="https://platprompt.github.io/work/offset/#prompt">Read prompt</a> · <a href="docs/prompts/offset.txt">TXT</a> · <a href="docs/demos/offset/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/still/">Live demo →</a> · <a href="https://platprompt.github.io/work/still/#prompt">Read prompt</a> · <a href="docs/prompts/still.txt">TXT</a> · <a href="docs/demos/still/">Source</a></td>
</tr>
</table>

### Editorial publishing

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/lowlight/"><img src="docs/previews/lowlight-4acc8ddb4de5.jpg" width="600" alt="Lowlight · Photography magazine"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/folio/"><img src="docs/previews/folio-48d159c34ba3.jpg" width="600" alt="Folio · Print design journal"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Lowlight</strong> · Photography magazine<br>Read three field essays, search the archive and keep a personal reading list.</td>
<td width="50%" valign="top"><strong>Folio</strong> · Print design journal<br>Read illustrated essays, explore the archive and save a reading list.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/lowlight/">Live demo →</a> · <a href="https://platprompt.github.io/work/lowlight/#prompt">Read prompt</a> · <a href="docs/prompts/lowlight.txt">TXT</a> · <a href="docs/demos/lowlight/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/folio/">Live demo →</a> · <a href="https://platprompt.github.io/work/folio/#prompt">Read prompt</a> · <a href="docs/prompts/folio.txt">TXT</a> · <a href="docs/demos/folio/">Source</a></td>
</tr>
</table>

### Online stores

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/posy/"><img src="docs/previews/posy-86f0b8c82ef3.jpg" width="600" alt="Posy · Flower delivery"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/nestwood/"><img src="docs/previews/nestwood-060de551e356.jpg" width="600" alt="Nestwood · Furniture shop"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Posy</strong> · Flower delivery<br>Choose a bouquet, select a size and follow a sample order from basket to collection.</td>
<td width="50%" valign="top"><strong>Nestwood</strong> · Furniture shop<br>Browse a modern furniture collection and explore individual pieces in an editorial storefront.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/posy/">Live demo →</a> · <a href="https://platprompt.github.io/work/posy/#prompt">Read prompt</a> · <a href="docs/prompts/posy.txt">TXT</a> · <a href="docs/demos/posy/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/nestwood/">Live demo →</a> · <a href="https://platprompt.github.io/work/nestwood/#prompt">Read prompt</a> · <a href="docs/prompts/nestwood.txt">TXT</a> · <a href="docs/demos/nestwood/">Source</a></td>
</tr>
</table>

### Agriculture

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/furrow/"><img src="docs/previews/furrow-1a25d6801a12.jpg" width="600" alt="Furrow · Farm shop"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/orchard/"><img src="docs/previews/orchard-33da472bea6f.jpg" width="600" alt="Orchard · Fruit picking visits"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Furrow</strong> · Farm shop<br>Browse weekly farm boxes, edit quantities and arrange a farm gate pickup.</td>
<td width="50%" valign="top"><strong>Orchard</strong> · Fruit picking visits<br>Check the harvest calendar and reserve a picking session for your group.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/furrow/">Live demo →</a> · <a href="https://platprompt.github.io/work/furrow/#prompt">Read prompt</a> · <a href="docs/prompts/furrow.txt">TXT</a> · <a href="docs/demos/furrow/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/orchard/">Live demo →</a> · <a href="https://platprompt.github.io/work/orchard/#prompt">Read prompt</a> · <a href="docs/prompts/orchard.txt">TXT</a> · <a href="docs/demos/orchard/">Source</a></td>
</tr>
</table>

### SaaS

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/trestle/"><img src="docs/previews/trestle-71445ee389c6.jpg" width="600" alt="Trestle · Project management SaaS"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/dock/"><img src="docs/previews/dock-a56ecae4d831.jpg" width="600" alt="Dock · Studio project planner"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Trestle</strong> · Project management SaaS<br>Compare plans and open a creative studio workspace to assign and move tasks.</td>
<td width="50%" valign="top"><strong>Dock</strong> · Studio project planner<br>Plan a studio sprint, move tasks between stages and restore archived work.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/trestle/">Live demo →</a> · <a href="https://platprompt.github.io/work/trestle/#prompt">Read prompt</a> · <a href="docs/prompts/trestle.txt">TXT</a> · <a href="docs/demos/trestle/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/dock/">Live demo →</a> · <a href="https://platprompt.github.io/work/dock/#prompt">Read prompt</a> · <a href="docs/prompts/dock.txt">TXT</a> · <a href="docs/demos/dock/">Source</a></td>
</tr>
</table>

### Dashboards

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/bayline/"><img src="docs/previews/bayline-f1023ef4b220.jpg" width="600" alt="Bayline · Order operations"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/pulse/"><img src="docs/previews/pulse-aef4dd0f80d5.jpg" width="600" alt="Pulse · Energy dashboard"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Bayline</strong> · Order operations<br>Inspect order status, receive inventory and export filtered fulfillment records.</td>
<td width="50%" valign="top"><strong>Pulse</strong> · Energy dashboard<br>Track and compare energy use across multiple rooms in a studio.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/bayline/">Live demo →</a> · <a href="https://platprompt.github.io/work/bayline/#prompt">Read prompt</a> · <a href="docs/prompts/bayline.txt">TXT</a> · <a href="docs/demos/bayline/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/pulse/">Live demo →</a> · <a href="https://platprompt.github.io/work/pulse/#prompt">Read prompt</a> · <a href="docs/prompts/pulse.txt">TXT</a> · <a href="docs/demos/pulse/">Source</a></td>
</tr>
</table>

### Web utilities

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/daymark/"><img src="docs/previews/daymark-85ed91bbe5b4.jpg" width="600" alt="Daymark · Daylight calculator"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/sprig/"><img src="docs/previews/sprig-9c071189d920.jpg" width="600" alt="Sprig · Plant finder"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Daymark</strong> · Daylight calculator<br>Calculate daylight times for a date and city in Thailand, in a warm cream and orange interface.</td>
<td width="50%" valign="top"><strong>Sprig</strong> · Plant finder<br>Find plants that suit the light and space you have, then explore the options before choosing.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/daymark/">Live demo →</a> · <a href="https://platprompt.github.io/work/daymark/#prompt">Read prompt</a> · <a href="docs/prompts/daymark.txt">TXT</a> · <a href="docs/demos/daymark/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/sprig/">Live demo →</a> · <a href="https://platprompt.github.io/work/sprig/#prompt">Read prompt</a> · <a href="docs/prompts/sprig.txt">TXT</a> · <a href="docs/demos/sprig/">Source</a></td>
</tr>
</table>

### Finance

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/claro/"><img src="docs/previews/claro-54711df0053b.jpg" width="600" alt="Claro · Personal loan simulator"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/ledger/"><img src="docs/previews/ledger-e03d7ff79bee.jpg" width="600" alt="Ledger · Monthly budget planner"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Claro</strong> · Personal loan simulator<br>Compare example payments, explore a repayment schedule and save a fictional borrowing scenario.</td>
<td width="50%" valign="top"><strong>Ledger</strong> · Monthly budget planner<br>Build a monthly budget, compare spending scenarios and save a plan.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/claro/">Live demo →</a> · <a href="https://platprompt.github.io/work/claro/#prompt">Read prompt</a> · <a href="docs/prompts/claro.txt">TXT</a> · <a href="docs/demos/claro/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/ledger/">Live demo →</a> · <a href="https://platprompt.github.io/work/ledger/#prompt">Read prompt</a> · <a href="docs/prompts/ledger.txt">TXT</a> · <a href="docs/demos/ledger/">Source</a></td>
</tr>
</table>

### Home services

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/relay/"><img src="docs/previews/relay-cd7de41e88b8.jpg" width="600" alt="Relay · Home repairs"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/neat/"><img src="docs/previews/neat-d0cf10af6b3b.jpg" width="600" alt="Neat · Home cleaning"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Relay</strong> · Home repairs<br>Describe a home repair, get an estimate, and choose a service time.</td>
<td width="50%" valign="top"><strong>Neat</strong> · Home cleaning<br>Choose rooms and extras, see a cleaning estimate and manage a visit.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/relay/">Live demo →</a> · <a href="https://platprompt.github.io/work/relay/#prompt">Read prompt</a> · <a href="docs/prompts/relay.txt">TXT</a> · <a href="docs/demos/relay/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/neat/">Live demo →</a> · <a href="https://platprompt.github.io/work/neat/#prompt">Read prompt</a> · <a href="docs/prompts/neat.txt">TXT</a> · <a href="docs/demos/neat/">Source</a></td>
</tr>
</table>

### Healthcare

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/northbank/"><img src="docs/previews/northbank-e51e7c393dab.jpg" width="600" alt="Northbank · Hospital directory"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/kindred/"><img src="docs/previews/kindred-0b50bde64e9c.jpg" width="600" alt="Kindred · Dental clinic"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Northbank</strong> · Hospital directory<br>Find a department or physician, plan a hospital visit and manage a fictional appointment.</td>
<td width="50%" valign="top"><strong>Kindred</strong> · Dental clinic<br>Find a dental service, choose a clinician, and try the appointment flow.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/northbank/">Live demo →</a> · <a href="https://platprompt.github.io/work/northbank/#prompt">Read prompt</a> · <a href="docs/prompts/northbank.txt">TXT</a> · <a href="docs/demos/northbank/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/kindred/">Live demo →</a> · <a href="https://platprompt.github.io/work/kindred/#prompt">Read prompt</a> · <a href="docs/prompts/kindred.txt">TXT</a> · <a href="docs/demos/kindred/">Source</a></td>
</tr>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/veil/"><img src="docs/previews/veil-1e81f02d9cf0.jpg" width="600" alt="Veil · Aesthetic clinic"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/vista/"><img src="docs/previews/vista-9c0a1d2def11.jpg" width="600" alt="Vista · Optical studio"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Veil</strong> · Aesthetic clinic<br>Explore a fictional aesthetic clinic, meet its providers and change an introductory visit.</td>
<td width="50%" valign="top"><strong>Vista</strong> · Optical studio<br>Browse eyewear, save favorite frames and schedule a visit with an optician.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/veil/">Live demo →</a> · <a href="https://platprompt.github.io/work/veil/#prompt">Read prompt</a> · <a href="docs/prompts/veil.txt">TXT</a> · <a href="docs/demos/veil/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/vista/">Live demo →</a> · <a href="https://platprompt.github.io/work/vista/#prompt">Read prompt</a> · <a href="docs/prompts/vista.txt">TXT</a> · <a href="docs/demos/vista/">Source</a></td>
</tr>
</table>

### Directories

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/commonplace/"><img src="docs/previews/commonplace-8e6830205202.jpg" width="600" alt="Commonplace · Coworking directory"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/atlas/"><img src="docs/previews/atlas-f37af425c4f0.jpg" width="600" alt="Atlas · Gallery directory"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Commonplace</strong> · Coworking directory<br>Search and compare coworking spaces, save favorites and manage a day pass.</td>
<td width="50%" valign="top"><strong>Atlas</strong> · Gallery directory<br>Find an exhibition, inspect the venue and plan your gallery walk.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/commonplace/">Live demo →</a> · <a href="https://platprompt.github.io/work/commonplace/#prompt">Read prompt</a> · <a href="docs/prompts/commonplace.txt">TXT</a> · <a href="docs/demos/commonplace/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/atlas/">Live demo →</a> · <a href="https://platprompt.github.io/work/atlas/#prompt">Read prompt</a> · <a href="docs/prompts/atlas.txt">TXT</a> · <a href="docs/demos/atlas/">Source</a></td>
</tr>
</table>

### Real estate

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/haven/"><img src="docs/previews/haven-97402a64ca39.jpg" width="600" alt="Haven · Real estate search"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/loft/"><img src="docs/previews/loft-9b1f715b98ff.jpg" width="600" alt="Loft · Apartment rentals"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Haven</strong> · Real estate search<br>Search for homes, see property details, and try booking a viewing.</td>
<td width="50%" valign="top"><strong>Loft</strong> · Apartment rentals<br>Explore rental apartments, compare floor plans and reserve a tour.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/haven/">Live demo →</a> · <a href="https://platprompt.github.io/work/haven/#prompt">Read prompt</a> · <a href="docs/prompts/haven.txt">TXT</a> · <a href="docs/demos/haven/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/loft/">Live demo →</a> · <a href="https://platprompt.github.io/work/loft/#prompt">Read prompt</a> · <a href="docs/prompts/loft.txt">TXT</a> · <a href="docs/demos/loft/">Source</a></td>
</tr>
</table>

### Travel

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/tide/"><img src="docs/previews/tide-1d364014572e.jpg" width="600" alt="Tide · Coastal stays"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/ridgeline/"><img src="docs/previews/ridgeline-aff0498802e8.jpg" width="600" alt="Ridgeline · Trail planner"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Tide</strong> · Coastal stays<br>Explore seaside stays, pick travel dates, and try the reservation flow.</td>
<td width="50%" valign="top"><strong>Ridgeline</strong> · Trail planner<br>Compare trails, reorder a weekend itinerary and save a packing checklist.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/tide/">Live demo →</a> · <a href="https://platprompt.github.io/work/tide/#prompt">Read prompt</a> · <a href="docs/prompts/tide.txt">TXT</a> · <a href="docs/demos/tide/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/ridgeline/">Live demo →</a> · <a href="https://platprompt.github.io/work/ridgeline/#prompt">Read prompt</a> · <a href="docs/prompts/ridgeline.txt">TXT</a> · <a href="docs/demos/ridgeline/">Source</a></td>
</tr>
</table>

### Education

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/lilt/"><img src="docs/previews/lilt-e99cb4c5efe2.jpg" width="600" alt="Lilt · English school"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/fieldwork/"><img src="docs/previews/fieldwork-df7dcf86aa36.jpg" width="600" alt="Fieldwork · Design school"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Lilt</strong> · English school<br>Take a short placement quiz, compare English courses and book a sample trial class.</td>
<td width="50%" valign="top"><strong>Fieldwork</strong> · Design school<br>Explore the design curriculum and try the first lesson.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/lilt/">Live demo →</a> · <a href="https://platprompt.github.io/work/lilt/#prompt">Read prompt</a> · <a href="docs/prompts/lilt.txt">TXT</a> · <a href="docs/demos/lilt/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/fieldwork/">Live demo →</a> · <a href="https://platprompt.github.io/work/fieldwork/#prompt">Read prompt</a> · <a href="docs/prompts/fieldwork.txt">TXT</a> · <a href="docs/demos/fieldwork/">Source</a></td>
</tr>
</table>

### Fitness

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/tempo/"><img src="docs/previews/tempo-b15c7115b944.jpg" width="600" alt="Tempo · Group fitness"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/stride/"><img src="docs/previews/stride-e334bd8de8b4.jpg" width="600" alt="Stride · Run club"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Tempo</strong> · Group fitness<br>Browse group fitness classes, find a time on the schedule, and try making a booking.</td>
<td width="50%" valign="top"><strong>Stride</strong> · Run club<br>Compare running routes, choose a pace and reserve a group run.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/tempo/">Live demo →</a> · <a href="https://platprompt.github.io/work/tempo/#prompt">Read prompt</a> · <a href="docs/prompts/tempo.txt">TXT</a> · <a href="docs/demos/tempo/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/stride/">Live demo →</a> · <a href="https://platprompt.github.io/work/stride/#prompt">Read prompt</a> · <a href="docs/prompts/stride.txt">TXT</a> · <a href="docs/demos/stride/">Source</a></td>
</tr>
</table>

### Restaurants

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/ember/"><img src="docs/previews/ember-6c314c2e8510.jpg" width="600" alt="Ember · Grill restaurant"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/crumb/"><img src="docs/previews/crumb-a914173b71d7.jpg" width="600" alt="Crumb · Bakery café"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Ember</strong> · Grill restaurant<br>Explore the grill menu and reserve a table for a meal at Ember.</td>
<td width="50%" valign="top"><strong>Crumb</strong> · Bakery café<br>Choose fresh bakes, adjust the box and schedule café pickup.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/ember/">Live demo →</a> · <a href="https://platprompt.github.io/work/ember/#prompt">Read prompt</a> · <a href="docs/prompts/ember.txt">TXT</a> · <a href="docs/demos/ember/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/crumb/">Live demo →</a> · <a href="https://platprompt.github.io/work/crumb/#prompt">Read prompt</a> · <a href="docs/prompts/crumb.txt">TXT</a> · <a href="docs/demos/crumb/">Source</a></td>
</tr>
</table>

### Beauty

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/dewpoint/"><img src="docs/previews/dewpoint-dd31943d5253.jpg" width="600" alt="Dewpoint · Beauty shop"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/bloom/"><img src="docs/previews/bloom-197543bcfaf0.jpg" width="600" alt="Bloom · Nail studio"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Dewpoint</strong> · Beauty shop<br>Explore a skincare collection and assemble a personal routine.</td>
<td width="50%" valign="top"><strong>Bloom</strong> · Nail studio<br>Preview nail colors, choose a service and manage a sample appointment.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/dewpoint/">Live demo →</a> · <a href="https://platprompt.github.io/work/dewpoint/#prompt">Read prompt</a> · <a href="docs/prompts/dewpoint.txt">TXT</a> · <a href="docs/demos/dewpoint/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/bloom/">Live demo →</a> · <a href="https://platprompt.github.io/work/bloom/#prompt">Read prompt</a> · <a href="docs/prompts/bloom.txt">TXT</a> · <a href="docs/demos/bloom/">Source</a></td>
</tr>
</table>

### Architecture

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/foldline/"><img src="docs/previews/foldline-cf04165fa318.jpg" width="600" alt="Foldline · Architecture studio"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/atrium/"><img src="docs/previews/atrium-74d3e493d4ae.jpg" width="600" alt="Atrium · Architecture studio"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Foldline</strong> · Architecture studio<br>Explore a practice through project studies and plan a design enquiry.</td>
<td width="50%" valign="top"><strong>Atrium</strong> · Architecture studio<br>Explore case studies and shortlist references for a project brief.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/foldline/">Live demo →</a> · <a href="https://platprompt.github.io/work/foldline/#prompt">Read prompt</a> · <a href="docs/prompts/foldline.txt">TXT</a> · <a href="docs/demos/foldline/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/atrium/">Live demo →</a> · <a href="https://platprompt.github.io/work/atrium/#prompt">Read prompt</a> · <a href="docs/prompts/atrium.txt">TXT</a> · <a href="docs/demos/atrium/">Source</a></td>
</tr>
</table>

### Construction

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/formwork/"><img src="docs/previews/formwork-252699f33038.jpg" width="600" alt="Formwork · Construction company"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/timber/"><img src="docs/previews/timber-fd46faf69d62.jpg" width="600" alt="Timber · Cabin builder"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Formwork</strong> · Construction company<br>Review past builds and prepare a sample project estimate.</td>
<td width="50%" valign="top"><strong>Timber</strong> · Cabin builder<br>Configure a timber cabin, compare upgrades and save a build estimate.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/formwork/">Live demo →</a> · <a href="https://platprompt.github.io/work/formwork/#prompt">Read prompt</a> · <a href="docs/prompts/formwork.txt">TXT</a> · <a href="docs/demos/formwork/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/timber/">Live demo →</a> · <a href="https://platprompt.github.io/work/timber/#prompt">Read prompt</a> · <a href="docs/prompts/timber.txt">TXT</a> · <a href="docs/demos/timber/">Source</a></td>
</tr>
</table>

### Manufacturing

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/forge/"><img src="docs/previews/forge-123847a9756c.jpg" width="600" alt="Forge · Industrial catalogue"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/kiln/"><img src="docs/previews/kiln-5ebf3feae012.jpg" width="600" alt="Kiln · Ceramic tile factory"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Forge</strong> · Industrial catalogue<br>Explore industrial equipment and build a sample quotation request.</td>
<td width="50%" valign="top"><strong>Kiln</strong> · Ceramic tile factory<br>Compare tile finishes, calculate coverage and prepare a sample order.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/forge/">Live demo →</a> · <a href="https://platprompt.github.io/work/forge/#prompt">Read prompt</a> · <a href="docs/prompts/forge.txt">TXT</a> · <a href="docs/demos/forge/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/kiln/">Live demo →</a> · <a href="https://platprompt.github.io/work/kiln/#prompt">Read prompt</a> · <a href="docs/prompts/kiln.txt">TXT</a> · <a href="docs/demos/kiln/">Source</a></td>
</tr>
</table>

### Legal services

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/alden/"><img src="docs/previews/alden-61a21542cd29.jpg" width="600" alt="Alden · Law firm"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/accord/"><img src="docs/previews/accord-7ce3ee64962e.jpg" width="600" alt="Accord · Mediation studio"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Alden</strong> · Law firm<br>Browse practice areas and arrange a fictional consultation.</td>
<td width="50%" valign="top"><strong>Accord</strong> · Mediation studio<br>Explore mediation services, meet the team and book an introductory call.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/alden/">Live demo →</a> · <a href="https://platprompt.github.io/work/alden/#prompt">Read prompt</a> · <a href="docs/prompts/alden.txt">TXT</a> · <a href="docs/demos/alden/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/accord/">Live demo →</a> · <a href="https://platprompt.github.io/work/accord/#prompt">Read prompt</a> · <a href="docs/prompts/accord.txt">TXT</a> · <a href="docs/demos/accord/">Source</a></td>
</tr>
</table>

### Insurance

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/shelter/"><img src="docs/previews/shelter-8c4de0c8524d.jpg" width="600" alt="Shelter · Insurance comparison"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/cover/"><img src="docs/previews/cover-b94ae9fa0c0e.jpg" width="600" alt="Cover · Travel insurance simulator"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Shelter</strong> · Insurance comparison<br>Compare sample plans and follow a fictional claim.</td>
<td width="50%" valign="top"><strong>Cover</strong> · Travel insurance simulator<br>Build a sample travel quote, compare plans and review a fictional trip pass.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/shelter/">Live demo →</a> · <a href="https://platprompt.github.io/work/shelter/#prompt">Read prompt</a> · <a href="docs/prompts/shelter.txt">TXT</a> · <a href="docs/demos/shelter/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/cover/">Live demo →</a> · <a href="https://platprompt.github.io/work/cover/#prompt">Read prompt</a> · <a href="docs/prompts/cover.txt">TXT</a> · <a href="docs/demos/cover/">Source</a></td>
</tr>
</table>

### Logistics

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/waypoint/"><img src="docs/previews/waypoint-f0b32ad95e3f.jpg" width="600" alt="Waypoint · Shipment tracking"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/harbor/"><img src="docs/previews/harbor-5fe012321ae7.jpg" width="600" alt="Harbor · Ocean freight planner"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Waypoint</strong> · Shipment tracking<br>Estimate a delivery and follow a parcel through its checkpoints.</td>
<td width="50%" valign="top"><strong>Harbor</strong> · Ocean freight planner<br>Compare sailing schedules, price a container load and save a route.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/waypoint/">Live demo →</a> · <a href="https://platprompt.github.io/work/waypoint/#prompt">Read prompt</a> · <a href="docs/prompts/waypoint.txt">TXT</a> · <a href="docs/demos/waypoint/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/harbor/">Live demo →</a> · <a href="https://platprompt.github.io/work/harbor/#prompt">Read prompt</a> · <a href="docs/prompts/harbor.txt">TXT</a> · <a href="docs/demos/harbor/">Source</a></td>
</tr>
</table>

### News

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/courier/"><img src="docs/previews/courier-7e977a8b4698.jpg" width="600" alt="The Courier · Local newspaper"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/dispatch/"><img src="docs/previews/dispatch-78c1b50f5578.jpg" width="600" alt="Dispatch · Transit news desk"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>The Courier</strong> · Local newspaper<br>Browse six reports, bookmark articles and build a personal digest.</td>
<td width="50%" valign="top"><strong>Dispatch</strong> · Transit news desk<br>Follow transit reports by line and build a personalized briefing.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/courier/">Live demo →</a> · <a href="https://platprompt.github.io/work/courier/#prompt">Read prompt</a> · <a href="docs/prompts/courier.txt">TXT</a> · <a href="docs/demos/courier/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/dispatch/">Live demo →</a> · <a href="https://platprompt.github.io/work/dispatch/#prompt">Read prompt</a> · <a href="docs/prompts/dispatch.txt">TXT</a> · <a href="docs/demos/dispatch/">Source</a></td>
</tr>
</table>

### Recruitment

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/shortlist/"><img src="docs/previews/shortlist-560c18ff6e37.jpg" width="600" alt="Shortlist · Job board"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/crew/"><img src="docs/previews/crew-43a19b8fae5e.jpg" width="600" alt="Crew · Remote careers"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Shortlist</strong> · Job board<br>Filter openings, inspect roles and track a sample application.</td>
<td width="50%" valign="top"><strong>Crew</strong> · Remote careers<br>Filter remote roles, apply with a sample profile and track your application.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/shortlist/">Live demo →</a> · <a href="https://platprompt.github.io/work/shortlist/#prompt">Read prompt</a> · <a href="docs/prompts/shortlist.txt">TXT</a> · <a href="docs/demos/shortlist/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/crew/">Live demo →</a> · <a href="https://platprompt.github.io/work/crew/#prompt">Read prompt</a> · <a href="docs/prompts/crew.txt">TXT</a> · <a href="docs/demos/crew/">Source</a></td>
</tr>
</table>

### Marketplace

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/loopmarket/"><img src="docs/previews/loopmarket-795e109c6371.jpg" width="600" alt="Loop Market · Secondhand marketplace"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/groove/"><img src="docs/previews/groove-c5fbea1a138b.jpg" width="600" alt="Groove · Record marketplace"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Loop Market</strong> · Secondhand marketplace<br>Shop three sellers in one bag and manage pickup and returns.</td>
<td width="50%" valign="top"><strong>Groove</strong> · Record marketplace<br>Dig through independent record shops, compare pressings and reserve a pickup.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/loopmarket/">Live demo →</a> · <a href="https://platprompt.github.io/work/loopmarket/#prompt">Read prompt</a> · <a href="docs/prompts/loopmarket.txt">TXT</a> · <a href="docs/demos/loopmarket/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/groove/">Live demo →</a> · <a href="https://platprompt.github.io/work/groove/#prompt">Read prompt</a> · <a href="docs/prompts/groove.txt">TXT</a> · <a href="docs/demos/groove/">Source</a></td>
</tr>
</table>

### Nonprofit

<table>
<tr>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/goodsoil/"><img src="docs/previews/goodsoil-46f4ccd6a657.jpg" width="600" alt="Goodsoil · Nonprofit"></a></td>
<td width="50%" align="center"><a href="https://platprompt.github.io/openwebx/demos/canopy/"><img src="docs/previews/canopy-052c3d8479dc.jpg" width="600" alt="Canopy · Forest restoration"></a></td>
</tr>
<tr>
<td width="50%" valign="top"><strong>Goodsoil</strong> · Nonprofit<br>Discover community projects and try a volunteer or donation flow.</td>
<td width="50%" valign="top"><strong>Canopy</strong> · Forest restoration<br>Explore restoration sites, sponsor a fictional grove and follow its growth.</td>
</tr>
<tr>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/goodsoil/">Live demo →</a> · <a href="https://platprompt.github.io/work/goodsoil/#prompt">Read prompt</a> · <a href="docs/prompts/goodsoil.txt">TXT</a> · <a href="docs/demos/goodsoil/">Source</a></td>
<td width="50%"><a href="https://platprompt.github.io/openwebx/demos/canopy/">Live demo →</a> · <a href="https://platprompt.github.io/work/canopy/#prompt">Read prompt</a> · <a href="docs/prompts/canopy.txt">TXT</a> · <a href="docs/demos/canopy/">Source</a></td>
</tr>
</table>

## Start from a demo

From a clean checkout of the chosen revision, run the following with Python 3.10 or newer. Use a new folder each time. Replace `vanta` with the directory name from the demo URL.

```sh
python scripts/copy_demo.py vanta ../vanta-preview
python -m http.server 8000 --bind 127.0.0.1 --directory ../vanta-preview
```

Visit [the local preview](http://127.0.0.1:8000/). The helper verifies each file against the checkout, retains local credits and adds the repository license. Gallery navigation and SEO metadata still refer to the original host. Review them and all image rights before adapting the site for another domain.

For visual parity, use a fresh browser profile, the same browser, fonts, viewport, pixel ratio and motion state. Compare the first screen, a detail and a completed action before asking Web Studio to change anything. Save a baseline and apply customizations in a separate folder. A generated build can differ even with identical settings.

## Install

For Claude Code, run these commands in your terminal.

```bash
claude plugin marketplace add platprompt/openwebx
claude plugin install openwebx@openwebx
```

For Codex, open the [plugin directory](plugins/openwebx/) and use the [Web Studio](plugins/openwebx/skills/web-studio/SKILL.md) or [Create](plugins/openwebx/skills/create/SKILL.md) skill in a host where it is installed.

## Start from a brief

For dashboards, use [Bayline](docs/prompts/bayline.txt) to plan a warehouse receiving task or [Pulse](docs/prompts/pulse.txt) to plan a time series investigation. Each prompt describes its data, layout, interaction and recovery checks.

Web Studio 0.4.2 plans pages, product motion and recovery from the same brief. Create handles immersive scenes. For physical products, specify component groups, travel axes, order and omitted constraints. For comparison sites, separate measured values from fictional samples and explain every delta. Test the main task with motion disabled.

```text
/openwebx:web-studio Build a flower shop with same-day delivery. --full
```

In Codex, use `$web-studio` with the same brief. Web Studio asks about unresolved decisions, then turns your answers into a [design prompt](plugins/openwebx/skills/web-studio/references/prompt-template.md). It plans pages, states and recovery paths before building.

| Request | Scope |
| --- | --- |
| `--full` | Propose the full visitor journey. |
| `--pages 5` | Agree on five page templates and fit supporting states into them. |
| `--pages "Home, Flowers, Delivery"` | Build the named pages and confirm where other actions belong. |
| `--prompt-only` | Return a prompt for editing without changing files. |

For an immersive story based on supplied content, use `/openwebx:create <theme> <content> --deep` or `$create`. Web Studio leads mixed projects and delegates individual 3D scenes to Create. Both share the [concept interview](plugins/openwebx/skills/web-studio/references/concept.md) and [SEO checks](plugins/openwebx/skills/web-studio/references/seo.md).

To prepare multiple draft briefs, save a UTF-8 JSON array such as `[{"idea":"Flowers","kind":"shop","pages":"5"},{"idea":"Team inbox","kind":"saas"}]` in `requests.json`. Run `python -X utf8 plugins/openwebx/skills/web-studio/scripts/scope.py --batch requests.json`. Each result is a plan for the interview. The available presets are site, shop, service, directory, app, saas, news, marketplace and portfolio.

## What you receive

| Request | Files and evidence |
| --- | --- |
| Plan only | An editable prompt, assumptions, page inventory, navigation and acceptance cases. |
| Complete website | Editable source, assets and credits, responsive pages and a route checklist. Portable sites include the CMS pack. For a multi-file export supply the hosting URL. |
| Working application | A runnable project, startup steps and tested flows. Identify mock data, credentials you still need and any server work. |
| CMS handoff | A ZIP containing the selected source or hosted wrapper, platform files, English and Thai setup instructions. Verify on staging. |
| Gallery example | Open **Live demo**, read **Prompt**, or download the repository and keep the complete demo folder. Check the photo credits before reuse. |

## Export a website

Ask for the destination and editing level in the same brief.

```text
$web-studio Build a flower shop with local delivery. --full
Confirm the concept first. Deliver a standalone site and a WordPress handoff.
I need editable product fields in WooCommerce. Include the template map,
media credits, SEO checks, simulated flows and a staging test plan.
```

Run from the repository root with Python 3.9 or newer. Choose a new output folder each time. The CLI packages existing files. Run the Skill in your agent first if you still need the design or code.

**A. Paste an editable HTML section.** Prepare `body.html` without document tags, `style.css` scoped to `.owx-page` and optional `script.js`. Inline the media. Try the [Daymark sample](examples/daymark/).

```bash
python -X utf8 plugins/openwebx/skills/web-studio/scripts/scope.py "Flower shop" --kind shop --pages 5
python -X utf8 plugins/openwebx/skills/web-studio/scripts/export.py examples/daymark dist/daymark --title "Daymark แผนที่แสง" --lang th
```

**B. Keep a complete site with multiple pages.** Package any gallery folder. This example points to the live magazine. For your own site, substitute its reviewed static folder, public HTTPS directory and title. Update canonical URLs and links before packing.

```bash
python -X utf8 plugins/openwebx/skills/web-studio/scripts/export.py docs/demos/lowlight dist/magazine --title "Lowlight" --lang en --site-url https://platprompt.github.io/openwebx/demos/lowlight/
```

Unzip `delivery.zip`. In A open `index.html`. In B upload the **contents** of `site/` to the specified directory, keep nested paths, then test `embed/site-url.txt`. The CMS files in B show that hosted site in a frame with a direct link. No command deploys a site.

| Destination | File to use | First step on a staging copy |
| --- | --- | --- |
| WordPress theme | `wordpress/openwebx-page.zip` | Upload the inner theme ZIP to a test site. |
| WordPress page | `wordpress/page-openwebx.php` | Add to a classic child theme and select the page template. |
| Gutenberg | `wordpress/custom-html.txt` | Paste into the page code editor. |
| Elementor | `elementor/page.json` or `elementor/html-widget.html` | Import the single-widget template or paste into an HTML widget. |
| Avada Fusion | `avada/fusion-code-block.html` | Insert a Code Block. |
| Shopify | `shopify/sections/openwebx.liquid` | Add the section to a duplicate theme and insert it in Customize. |
| Webflow | `webflow/code-embed.html` | Use Code Embed. If SPLIT-REQUIRED is present, split the section or use B. |
| Divi, Wix, Squarespace, Framer, Ghost, Drupal, Adobe Commerce | `embed/fragment.html` or hosted URL | Select the platform's custom HTML or embed feature where permitted. |
| Joomla | `embed/site-url.txt` in B | Use an Iframe Wrapper menu item. |
| WooCommerce | WordPress layout plus native commerce blocks | Connect real products, inventory and checkout separately. |

**C. Rebuild with native CMS fields.** Mode B includes `cms/pages.json` and the full source. Use one row per HTML document to assign a target template, map content and review links. Check interactive states separately. See the [migration walkthrough](plugins/openwebx/skills/web-studio/references/cms.md#map-pages-to-a-native-editor). The map is a worksheet, not a CMS import file.

Read [step-by-step CMS instructions in English](plugins/openwebx/skills/web-studio/references/cms.md) or [ภาษาไทย](plugins/openwebx/skills/web-studio/references/export.md). Both are included in the pack. These are starting layouts. Native fields, editable builder widgets, server authentication, orders, email and payments require destination-specific integration. For organic search, publish indexable HTML at your own URLs. Test the actual platform before promising compatibility.

## CMS Integration Prompt

Every `delivery.zip` includes [CMS-INTEGRATION.md](plugins/openwebx/skills/web-studio/references/cms-integration.md). Select the destination when exporting, or give the receiving agent the name later. Example for a site the owner wants to edit in Elementor:

```bash
python -X utf8 plugins/openwebx/skills/web-studio/scripts/export.py docs/demos/lowlight dist/lowlight-elementor --title "Lowlight" --lang en --site-url https://platprompt.github.io/openwebx/demos/lowlight/ --cms elementor --native
```

Give the AI the ZIP and this message:

```text
Read CMS-INTEGRATION.md inside delivery.zip. Implement the selected CMS integration
in the local project. Keep the original intact. Return the files, field map,
installation steps, tests, missing connections and rollback steps. Do not publish.
```

`--cms` accepts `wordpress-theme`, `wordpress-page`, `gutenberg`, `elementor`, `avada`, `divi`, `woocommerce`, `shopify`, `webflow`, `wix`, `squarespace`, `framer`, `ghost`, `drupal`, `joomla` and `adobe-commerce`. For other platforms, omit the flag and specify the exact platform in your message.

`--native` tells the receiving AI to build individually editable fields. The ZIP includes source and starter files. The AI still has to implement the templates and verify them in the destination. The sample URL points to PlatPrompt. Supply your own approved URL before using a hosted wrapper.

## Run locally

Use Python 3.9 or newer. Node.js enables JavaScript syntax checks. Serve the gallery from the repository root.

```bash
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open [localhost:8000](http://127.0.0.1:8000/). To check the plugin and gallery on Windows, set `$env:PYTHONUTF8 = "1"` in PowerShell before running the tests.

```bash
python scripts/validate.py
python -m unittest discover -s tests -v
```

## Keep demos and prompts together

Review the home page, a business detail and the final action at phone and desktop widths. Compare them with sections 1, 3, 4 and 7 of the paired prompt. Recheck the visible product, imagery, model or variant, type and color against section 2. Test reload and Back. Update the screenshot and run `python scripts/refresh_previews.py` if the opening screen changed.

Run `python scripts/check_journeys.py` to inventory linked documents, hash routes and button labels. A route can change a filter or a tab. Its presence does not prove a completed customer journey. Run `python scripts/check_visitors.py`, `python scripts/check_layout.py` and `python scripts/check_dashboards.py` to exercise the visitor guide, selected interactions and layout regressions. These checks need Playwright and Chromium.

`python scripts/check_demo_pairs.py` reports changes since the last paired review. After comparing a changed demo and its prompt, record just the reviewed slugs with `python scripts/check_demo_pairs.py --record driftline` and commit the updated fixture with them. Matching hashes detect drift only. They cannot judge the quality or factual accuracy of the content.

## Check demo photography

Keep one source photo exclusive to one site. Give each visible placement on a page its own image. Keep the same product identifiable across list, detail and receipt states. A responsive file set is one placement.

Run `python -B -m unittest discover -s tests` to check exact image hashes and shared photo references. For the visual pass install `pyvips[binary]`, Playwright and its Chromium browser, then run `python scripts/check_demo_photos.py`. Set BROWSER_CHANNEL to chrome to use an installed Chrome. It checks the entry state of each HTML document at 320, 390 and 1440 CSS pixels plus near-duplicate photos. Inspect crops and interactive states manually too.

## Credits

Photo sources appear in each applicable demo’s `CREDITS.md`. Their original licenses apply. The 3D tools use [Poly Haven](https://polyhaven.com) CC0 assets, simplex noise by Ashima Arts and Stefan Gustavson (MIT), three.js and GSAP from jsDelivr.

[MIT license](LICENSE) © BIQDADDY


Run `python scripts/refresh_previews.py` with FFmpeg installed after recapturing screenshots in `docs/covers`. The README and live gallery use smaller JPEGs with versioned names. Keep the original WebP images for detail pages and fallback.
