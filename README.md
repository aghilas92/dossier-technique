# Portfolio Professionnel - Aghilas

Site web CV moderne et élégant présentant mon parcours professionnel, ma société Agile, et mes compétences.

## 🚀 Démo en ligne

Une fois déployé sur GitHub Pages, votre site sera accessible à : `https://aghilas92.github.io/dossier-technique/`

## ✨ Fonctionnalités

- ✅ Design moderne avec gradients et glassmorphism
- ✅ Animations fluides et effets de scroll
- ✅ Navigation responsive avec menu mobile
- ✅ Sections complètes : À Propos, Société Agile, Expérience, Compétences, Formation, Contact
- ✅ Formulaire de contact avec validation
- ✅ Optimisé pour tous les appareils (mobile, tablette, desktop)
- ✅ SEO optimisé

## 📁 Structure du projet

```
dossier-technique/
├── index.html          # Structure HTML du site
├── style.css           # Styles et design
├── script.js           # Interactions JavaScript
├── photo-profil.jpg    # Photo de profil
└── README.md           # Ce fichier
```

## 🎨 Personnalisation

### 1. Informations personnelles

Ouvrez `index.html` et modifiez les sections suivantes :

**Hero Section (lignes ~50-70)** :
- Titre et sous-titre
- Liens sociaux (LinkedIn, GitHub, Email)

**À Propos (lignes ~75-105)** :
- Texte de présentation
- Statistiques (années d'expérience, projets, clients)

**Société Agile (lignes ~110-155)** :
- Description de votre société
- Services proposés

### 2. Expériences professionnelles

Dans la section `#experience` (lignes ~160-270), modifiez ou ajoutez des items :

```html
<div class="timeline-item">
    <div class="timeline-dot"></div>
    <div class="timeline-content glass">
        <div class="timeline-header">
            <h3>Votre Poste</h3>
            <span class="timeline-date">Dates</span>
        </div>
        <h4 class="timeline-company">Nom Entreprise</h4>
        <p class="timeline-description">Description</p>
        <ul class="timeline-achievements">
            <li>Réalisation 1</li>
            <li>Réalisation 2</li>
        </ul>
        <div class="timeline-tags">
            <span class="tag">Technologie 1</span>
            <span class="tag">Technologie 2</span>
        </div>
    </div>
</div>
```

### 3. Compétences

Section `#skills` (lignes ~275-380) - Ajustez les pourcentages :

```html
<div class="skill-item">
    <div class="skill-info">
        <span>Nom Compétence</span>
        <span>XX%</span>
    </div>
    <div class="skill-bar">
        <div class="skill-progress" style="width: XX%"></div>
    </div>
</div>
```

### 4. Formation

Section `#education` (lignes ~385-450) - Modifiez vos diplômes et certifications.

### 5. Contact

Section `#contact` (lignes ~455-520) - Mettez à jour :
- Email
- Téléphone
- Localisation

## 📧 Configuration du formulaire de contact

Le formulaire utilise **Formspree** (gratuit et simple) :

1. Allez sur [formspree.io](https://formspree.io)
2. Créez un compte gratuit
3. Créez un nouveau formulaire
4. Copiez votre Form ID
5. Dans `script.js` (ligne ~135), décommentez et modifiez :

```javascript
const response = await fetch('https://formspree.io/f/VOTRE_FORM_ID', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json'
    },
    body: JSON.stringify(data)
});
```

## 🌐 Déploiement sur GitHub Pages

### Méthode 1 : Via l'interface GitHub

1. **Créer un repository** :
   - Allez sur github.com
   - Cliquez sur "New repository"
   - Nom : `dossier-technique` (ou autre nom)
   - Public
   - Cliquez "Create repository"

2. **Upload des fichiers** :
   - Dans le repository, cliquez "Add file" → "Upload files"
   - Glissez tous vos fichiers (index.html, style.css, script.js, photo-profil.jpg)
   - Cliquez "Commit changes"

3. **Activer GitHub Pages** :
   - Allez dans Settings → Pages
   - Source : "Deploy from a branch"
   - Branch : "main" ou "master", folder : "/ (root)"
   - Cliquez "Save"

4. **Accéder au site** :
   - Attendez 1-2 minutes
   - Votre site sera disponible à : `https://aghilas92.github.io/dossier-technique/`

### Méthode 2 : Via Git (ligne de commande)

```bash
# Si Git n'est pas encore initialisé
git init
git add .
git commit -m "Initial commit - Portfolio website"

# Ajouter le repository distant
git remote add origin https://github.com/aghilas92/dossier-technique.git

# Push vers GitHub
git branch -M main
git push -u origin main
```

Puis suivez l'étape 3 de la Méthode 1 pour activer GitHub Pages.

## 🔧 Développement local

Pour tester le site en local :

1. Ouvrez simplement `index.html` dans votre navigateur
2. Ou utilisez un serveur local (recommandé) :

**Avec Python** :
```bash
# Python 3
python -m http.server 8000

# Puis ouvrez http://localhost:8000
```

**Avec Node.js** :
```bash
npx serve

# Puis ouvrez l'URL affichée
```

**Avec VS Code** :
- Installez l'extension "Live Server"
- Clic droit sur `index.html` → "Open with Live Server"

## 🎨 Personnalisation des couleurs

Dans `style.css`, modifiez les variables CSS (lignes 1-15) :

```css
:root {
    --primary-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    --secondary-gradient: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    --accent-gradient: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    /* ... autres variables ... */
}
```

## 📱 Compatibilité

- ✅ Chrome, Firefox, Safari, Edge (versions récentes)
- ✅ Mobile responsive
- ✅ Tablettes
- ✅ Desktop (toutes résolutions)

## 🐛 Dépannage

**Le site ne s'affiche pas correctement** :
- Vérifiez que tous les fichiers sont au même niveau (même dossier)
- Vérifiez que `photo-profil.jpg` existe

**Le formulaire ne fonctionne pas** :
- Configurez Formspree (voir section Configuration du formulaire)
- Vérifiez votre connexion internet

**GitHub Pages ne déploie pas** :
- Attendez 2-5 minutes après activation
- Vérifiez que le repository est Public
- Vérifiez les Settings → Pages

## 📄 Licence

Ce projet est libre d'utilisation pour votre usage personnel et professionnel.

## 🤝 Support

Pour toute question, n'hésitez pas à me contacter via le formulaire du site ou par email.

---

**Fait avec ❤️ par Aghilas - Société Agile**
