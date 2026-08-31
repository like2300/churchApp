(function () {
    'use strict';

    // ---------------------------------------------------------------
    //  HELPERS
    // ---------------------------------------------------------------
    const $ = (sel) => document.querySelector(sel);
    const path = window.location.pathname;
    const re = (pattern) => new RegExp(pattern).test(path);

    // step by CSS selector (returns null if element is absent)
    function s(sel, title, description, side, align) {
        if (!sel || !$(sel)) return null;
        return {
            element: sel,
            popover: { title: title, description: description, side: side || 'right', align: align || 'start' },
        };
    }

    // step by CSS selector, only if the element is VISIBLE (display != none)
    function vs(sel, title, description, side, align) {
        const el = $(sel);
        if (!el || el.getClientRects().length === 0) return null;
        return {
            element: sel,
            popover: { title: title, description: description, side: side || 'right', align: align || 'start' },
        };
    }

    // step by DOM node
    function n(node, title, description, side) {
        if (!node) return null;
        return {
            element: node,
            popover: { title: title, description: description, side: side || 'right', align: 'start' },
        };
    }

    const compact = (list) => list.filter((x) => !!x);

    // ---------------------------------------------------------------
    //  ÉTAPES COMMUNES (toutes les pages)
    // ---------------------------------------------------------------
    function commonSteps() {
        return compact([
            s('#sidebar', 'Menu latéral',
                'Toutes les sections de gestion de votre église sont ici. Les étapes suivantes décrivent chaque lien, selon votre rôle d\'utilisateur.'),
            s('#nav-supervision', 'Supervision (Pasteur Principal)',
                'Tableau de bord mondial du réseau Dhavant Croissance : toutes les paroisses, leurs effectifs et leurs activités, sans quitter cette vue.',
                'right'),
            s('#nav-church-add', 'Nouvelle Paroisse',
                'Ajoute une paroisse au réseau depuis l\'espace Supervision.',
                'right'),
            s('#nav-dashboard', 'Tableau de bord',
                'Vue d\'ensemble de VOTRE paroisse : indicateurs clés, actions rapides (Nouveau Culte, Nouveau Membre, Noter Présence, Alertes) et export des données.',
                'right'),
            s('#nav-staff', 'Staff (Comptes)',
                'Gérez les comptes de votre paroisse : ajouter un agent, modifier ses droits (Admin / Agent) ou consulter son accès.',
                'right'),
            s('#nav-members', 'Membres',
                'La base de vos fidèles : rechercher, filtrer, ajouter ou ouvrir la fiche d\'un membre et son journal de présences.',
                'right'),
            s('#nav-attendance', 'Présences',
                'Enregistrez la présence des fidèles à chaque culte : mode individuel (par membre) ou mode global (par catégories).',
                'right'),
            s('#nav-cultes', 'Cultes',
                'Planifiez et suivez vos sessions de culte : statistiques par session, filtres et saisie des présences.',
                'right'),
            s('#nav-alerts', 'Alertes',
                'Fiches des fidèles absents depuis plus de 30 jours, pour le suivi pastoral. Résolvez une alerte après une visite ou un appel.',
                'right'),
            s('#nav-statistics', 'Statistiques',
                'Graphiques et indicateurs d\'activité : présences par type de culte, répartition par genre, évolution mensuelle.',
                'right'),
            n($('a[href*="logout"]'), 'Déconnexion',
                'Quittez votre session en toute sécurité : bouton rouge toujours disponible en bas du menu latéral.', 'right'),
        ]);
    }

    // ---------------------------------------------------------------
    //  GUIDES PAR PAGE (l'ordre détermine la priorité de détection)
    // ---------------------------------------------------------------
    const guides = [

        // ---- SUPERVISION : formulaire paroisse (ajout / édition) ----
        {
            name: 'church-form-global',
            when: () => path === '/dashboard/global/church/add/' || re('^/dashboard/global/church/[0-9]+/edit/$'),
            steps: () => compact([
                s('main h1', '1. Formulaire de la paroisse',
                    'Créez ou modifiez une paroisse du réseau Dhavant Croissance. Le formulaire est volontairement simple : toutes les données de gestion sont saisies plus tard par le personnel local.'),
                s('#church-form', '2. Les champs du formulaire',
                    '« Nom officiel de la paroisse » et « Zone / Département géographique ». Deux informations suffisent pour démarrer une paroisse sur le réseau.'),
                s('#church-form button[type="submit"]', '3. Validation',
                    'Cliquez sur le bouton bleu pour enregistrer. La paroisse apparaîtra immédiatement dans le tableau de bord de supervision.', 'bottom'),
            ]),
        },

        // ---- SUPERVISION : compte utilisateur global ----
        {
            name: 'user-form-global',
            when: () => path.indexOf('/user/add/') > -1 || path.indexOf('/dashboard/global/user/') > -1,
            steps: () => compact([
                s('main h1', '1. Création d\'un accès',
                    'Créez un compte utilisateur qui pourra gérer la paroisse : un identifiant, un téléphone, un rôle et un mot de passe provisoire.'),
                s('#global-user-form', '2. Formulaire de l\'accès',
                    'Le rôle détermine les droits : ADMIN_CHURCH (gestion complète) ou AGENT (membres et présences uniquement).'),
                s('#global-user-form button[type="submit"]', '3. Validation',
                    'Le compte est créé avec un mot de passe provisoire que l\'utilisateur pourra modifier ensuite.', 'bottom'),
            ]),
        },

        // ---- SUPERVISION : détail d'une paroisse ----
        {
            name: 'church-detail-global',
            when: () => re('^/dashboard/global/church/[0-9]+/$'),
            steps: () => compact([
                s('main h1', '1. Fiche de la paroisse',
                    'Vue complète d\'une paroisse : son nom, sa zone géographique, et les boutons « Modifier » (fiche) et « Export complet » (Excel).'),
                s('#church-stats', '2. Indicateurs de la paroisse',
                    'Quatre chiffres clés : Membres Actifs, Visiteurs, Présences du mois, Total Cultes.'),
                s('#church-access', '3. Gestion des accès',
                    'Liste des utilisateurs autorisés à gérer cette paroisse, avec leur rôle et leur statut. Bouton « Créer un accès » pour ajouter un collaborateur.'),
                n($('#church-access table tbody tr'), '4. Actions sur un utilisateur',
                    'Pour chaque utilisateur : consulter le mot de passe (œil), modifier son compte, ou le retirer.', 'left'),
            ]),
        },

        // ---- SUPERVISION : tableau de bord mondial ----
        {
            name: 'global-dashboard',
            when: () => path === '/dashboard/global/',
            steps: () => compact([
                s('#super-title', '1. Titre de la page',
                    'Espace « Supervision » réservé au Pasteur Principal. Vue globale de TOUTES les paroisses du réseau Dhavant Croissance.', 'bottom'),
                s('#churchSearch', '2. Recherche instantanée',
                    'Tapez le nom d\'une paroisse ou d\'une zone pour filtrer le tableau en temps réel, sans recharger la page.', 'bottom'),
                s('#btn-add-church', '3. Ajouter une paroisse',
                    'Ouvre le formulaire de création d\'une nouvelle paroisse pour étendre le réseau.', 'left'),
                s('.supervision-layout .grid', '4. Statistiques rapides',
                    'Trois indicateurs du réseau, mis à jour automatiquement : paroisses actives, fidèles enregistrés, sessions de cultes archivées.', 'bottom'),
                s('#stat-churches', '4a. Réseau Global',
                    'Nombre total de paroisses actives dans le réseau.', 'bottom'),
                s('#stat-members', '4b. Effectif Total',
                    'Nombre total de fidèles enregistrés dans toutes les paroisses (actifs + visiteurs).', 'bottom'),
                s('#stat-cultes', '4c. Activité Archivée',
                    'Nombre total de sessions de cultes enregistrées sur le réseau.', 'bottom'),
                s('.super-table thead', '5. Tableau des paroisses',
                    'Chaque ligne = une paroisse. Colonnes : Paroisse (nom + logo), Zone géographique, Membres, Actions.', 'bottom'),
                n($('.super-table tbody tr .flex.justify-end'), '6. Actions de gestion',
                    'Pour chaque paroisse : « Gérer » ouvre sa fiche détaillée ; la corbeille supprime (avec confirmation) ; l\'icône Excel exporte ses données.', 'left'),
            ]),
        },

        // ---- RAPPORT ANNUEL MDEVISP ----
        {
            name: 'mdevisp-annual',
            when: () => path.indexOf('/mdevisp/annual') === 0,
            steps: () => compact([
                s('main h1', '1. Rapport annuel MDEVISP',
                    'Synthèse complète de l\'année : cultes, présences, effectif et moyenne de participation annuelle.'),
                s('#annual-cards', '2. Indicateurs annuels',
                    'Total Cultes, Total Présences, Effectif et Moyenne Annuelle (%) — ce dernier est comparé au seuil officiel MDEVISP.'),
                s('#chart-annual', '3. Évolution mensuelle',
                    'Graphique de la participation mois par mois. Les barres sont colorées selon le seuil d\'alerte (rouge < 40 %, orange 40–60 %, vert ≥ 60 %).', 'bottom'),
                s('table', '4. Détail mensuel',
                    'Un tableau trimestriel par mois : cultes, présences, pourcentage et état (Critique / Moyen / Bon). La ligne TOTAL résume l\'année.', 'bottom'),
            ]),
        },

        // ---- RAPPORT MENSUEL MDEVISP ----
        {
            name: 'mdevisp',
            when: () => path === '/mdevisp/',
            steps: () => compact([
                s('.report-container.no-print.mb-10', '1. Barre de contrôle',
                    'Choisissez le mois et l\'année puis « Filtrer ». Vous pouvez imprimer le rapport en A4 ou l\'exporter en Excel / Word.', 'bottom'),
                s('.report-container > .page:first-child, .cover-page', '2. Page de garde',
                    'Première page : logo, nom de l\'église et titre « RAPPORT MENSUEL MDEVISP ».'),
                n($('.kpi-card') ? $('.kpi-card').parentElement : null, '3. Résumé exécutif',
                    'Les indicateurs clés : Taux de participation (comparé au seuil MDEVISP de 40 %), Total fréquentation, Membres actifs, Nouveaux membres.', 'top'),
                s('#genreChart', '4. Analyse démographique',
                    'Répartition des présences par sexe (hommes / femmes / enfants) avec commentaire pastoral.'),
                s('#typeChart', '5. Dynamique des cultes',
                    'Décomposition par type de culte : matinaux (N), vespéraux (M), dominicaux (T), avec le détail de chaque session.'),
                s('.insight-box', '6. Analyse automatisée',
                    'Le système rédige une analyse automatique (moyenne par session, leviers de croissance, recommandations). Vous pouvez annoter le document.'),
                s('.print-only .signature, .page:last-child', '7. Conclusion & signatures',
                    'Dernière page : conclusion, méthode et blocs de signature (Administrateur / Pasteur).'),
            ]),
        },

        // ---- RAPPORT ADMINISTRATIF ----
        {
            name: 'report-generate',
            when: () => path.indexOf('/report/generate') === 0,
            steps: () => compact([
                s('main h1', '1. Rapport administratif',
                    'Document officiel généré automatiquement pour une période donnée, prêt à être imprimé ou exporté.'),
                s('.max-w-5xl > .bg-gradient-to-r', '2. En-tête du rapport',
                    'Église, localisation, période et numéro de rapport.'),
                s('#report-stats', '3. Statistiques générales',
                    'Total Membres, Membres Actifs, Visiteurs et Cultes sur la période.'),
                s('#report-genre', '4. Répartition par genre',
                    'Hommes, Femmes et Enfants — la base de l\'analyse MDEVISP.'),
                s('#report-types', '5. Présences par type de culte',
                    'Barres de progression : le nombre de présences et le pourcentage pour chaque type de culte.'),
                s('#report-top', '6. Cultes les plus fréquentés',
                    'Le classement des cultes qui ont mobilisé le plus de personnes.'),
                s('#report-pastoral', '7. Suivi pastoral',
                    'Le nombre d\'alertes d\'absence non résolues, pour les visites pastorales.'),
                s('.no-print a, .no-print button', '8. Export / Impression',
                    '« Télécharger en DOCX » ou « Imprimer en PDF » pour partager le rapport.', 'bottom'),
            ]),
        },

        // ---- STATISTIQUES ----
        {
            name: 'statistics',
            when: () => path.indexOf('/statistics') === 0,
            steps: () => compact([
                s('main h1', '1. Statistiques',
                    'Vue analytique de l\'activité de votre paroisse : graphiques, indicateurs et données détaillées.'),
                s('main a[href*="mdevisp"]', '2. Centre de Rapports',
                    'Accès direct aux rapports officiels MDEVISP et aux exports Excel.', 'left'),
                s('#stats-filters', '3. Filtres',
                    'Filtrez par période (date début / date fin) et par type de culte. Cliquez sur « Filtrer » pour actualiser les graphiques.', 'bottom'),
                s('#stats-cards', '4. Indicateurs clés',
                    'Six chiffres : Membres, Visiteurs, Actifs, Cultes, Présences et le Taux de participation (%).', 'bottom'),
                s('#stats-charts', '5. Graphiques',
                    'Présences par type de culte (barres) et Répartition par genre (donut).'),
                s('#chart-months', '6. Évolution mensuelle',
                    'La courbe des présences sur les 12 derniers mois pour mesurer la croissance.', 'bottom'),
                s('#stats-table', '7. Données détaillées',
                    'Tableau par type de culte : présences, pourcentage et barre de visualisation.', 'bottom'),
            ]),
        },

        // ---- ALERTES ----
        {
            name: 'alerts',
            when: () => path.indexOf('/alerts') === 0 && path !== '/alerts/export/',
            steps: () => compact([
                s('main h1', '1. Alertes d\'absence',
                    'Suivi des membres actifs absents depuis plus de 30 jours. Ces alertes servent au suivi pastoral.'),
                s('.bg-blue-50', '2. Comment ça marche ?',
                    'Le système génère automatiquement une alerte pour tout membre actif absent au-delà du délai configuré. Une visite ou un appel est recommandé.', 'bottom'),
                s('#alerts-grid', '3. Fiches d\'alerte',
                    'Chaque carte montre le membre concerné, sa dernière présence, la date de l\'alerte et son statut ABSENT.'),
                s('#alerts-grid a', '4. Voir profil',
                    'Le bouton bleu ouvre la fiche du membre pour consulter son journal.', 'bottom'),
                s('#alerts-grid button[onclick*="openResolveModal"]', '5. Résoudre l\'alerte',
                    'Le bouton vert ouvre une fenêtre pour marquer l\'alerte comme résolue, avec des notes pastorales optionnelles.', 'bottom'),
            ]),
        },

        // ---- CULTES : formulaire ----
        {
            name: 'culte-form',
            when: () => path.indexOf('/culte-sessions/create') === 0,
            steps: () => compact([
                s('#culte-form', '1. Nouvelle session de culte',
                    'Créez une session (culte dominical, étude biblique, réveil...) qui servira à noter les présences.'),
                s('#culte-form select', '2. Type de culte',
                    'Choisissez le type de culte de la session.', 'bottom'),
                s('#culte-form button[type="submit"]', '3. Enregistrer',
                    '« Créer la Session » : la session sera associée automatiquement à votre paroisse.', 'bottom'),
            ]),
        },

        // ---- CULTES : liste ----
        {
            name: 'culte-list',
            when: () => path === '/culte-sessions/',
            steps: () => compact([
                s('main h1', '1. Sessions de culte',
                    'Gérez et consultez les statistiques de vos cultes.'),
                s('#culte-stats', '2. Indicateurs',
                    'Total Cultes, Total Présences, Total Hommes, Total Femmes, Total Enfants.', 'bottom'),
                s('#culte-table table', '3. Tableau des sessions',
                    'Chaque ligne est un culte : date, type, thème, officiant, total et répartition H/F/E, présents actifs et absents.'),
                s('#culte-filter-btn', '4. Filtres',
                    'Le bouton flottant « Filtres » ouvre une fenêtre pour filtrer par type de culte ou par période.', 'left'),
                s('#culte-table td:nth-child(11), #culte-table .p-2', '5. Actions par culte',
                    'Modifier la présence globale (crayon) ou saisir une présence (plus vert).', 'left'),
            ]),
        },

        // ---- PRÉSENCES : édition présence globale ----
        {
            name: 'global-attendance-edit',
            when: () => re('^/attendance/global/[0-9]+/edit/$'),
            steps: () => compact([
                s('main h1', '1. Modifier la présence globale',
                    'Corrigez les chiffres de présences pour ce culte précis.'),
                s('form input[name="hommes"]', '2. Hommes / Femmes / Enfants',
                    'Ajustez le nombre de présents de chaque catégorie ; le total se met à jour automatiquement.', 'bottom'),
                s('#totalDisplay', '3. Total automatique',
                    'Le bandeau vert affiche le nombre total de personnes.', 'bottom'),
                s('form button[type="submit"]', '4. Enregistrer',
                    'Validation des nouvelles valeurs.', 'bottom'),
            ]),
        },

        // ---- PRÉSENCES GLOBALE ----
        {
            name: 'global-attendance',
            when: () => path === '/attendance/global/',
            steps: () => compact([
                s('main h1', '1. Présence Globale',
                    'Enregistrez le nombre total de présents par catégorie, sans pointer chaque personne.'),
                s('#global-select', '2. Sélectionner le culte',
                    'Choisissez la date, puis la session de culte. Si une présence existe déjà, le système vous le signale.'),
                s('#global-counts', '3. Nombre de présents',
                    'Saisissez Hommes (👨), Femmes (👩) et Enfants (👶). Le total s\'affiche automatiquement dans le bandeau vert.', 'bottom'),
                s('#global-visitors', '4. Visiteurs pour promotion',
                    'Cochez les visiteurs présents : ils seront promus automatiquement en membres actifs une fois le quota atteint.'),
                s('#recent-cultes', '5. Cultes récents',
                    'Vérification rapide : les derniers cultes avec l\'état de leur présence (enregistrée ou non).', 'bottom'),
            ]),
        },

        // ---- PRÉSENCES ----
        {
            name: 'attendance',
            when: () => path.indexOf('/attendance') === 0,
            steps: () => compact([
                s('main h1', '1. Enregistrement des présences',
                    'Deux modes pour pointer les fidèles lors d\'un culte : individuel ou global.'),
                s('#btn-individuel', '2. Mode Individuel',
                    'Cliquez pour pointer chaque membre un par un.', 'bottom'),
                s('#btn-global', '3. Mode Global',
                    'Cliquez pour enregistrer uniquement le nombre total de présents par catégorie.', 'bottom'),
                vs('#mode-individuel form input[name="search"]', '4. Rechercher un membre',
                    'Tapez le nom ou prénom du fidèle, puis cliquez sur son profil pour ouvrir la fenêtre de présence et valider.', 'bottom'),
                vs('#mode-global', '5. Mode Global (détail)',
                    'Choisissez le culte, puis saisissez le nombre d\'hommes, femmes et enfants. Le total se calcule automatiquement.', 'bottom'),
                vs('#visitor-list-container', '6. Visiteurs pour promotion',
                    'Cocher un visiteur met à jour automatiquement les totaux de sa catégorie (genre).', 'bottom'),
            ]),
        },

        // ---- CARTE DE MEMBRE ----
        {
            name: 'card-form',
            when: () => path.indexOf('/cards/create') === 0,
            steps: () => compact([
                s('#card-member-info', '1. Membre concerné',
                    'La fiche du membre pour lequel vous créez la carte (ou la sélection d\'un membre).'),
                s('#card-form', '2. Formulaire de carte',
                    'Choisissez le membre, la date d\'émission, la date d\'expiration et le statut de la carte.'),
                s('#existing-cards', '3. Cartes existantes',
                    'La liste des cartes déjà émises avec leur statut : Active, Expirée ou Perdue.', 'bottom'),
            ]),
        },

        // ---- STAFF : formulaire ----
        {
            name: 'staff-form',
            when: () => path.indexOf('/staff/add') === 0 || re('^/staff/[0-9]+/edit/$'),
            steps: () => compact([
                s('main h1', '1. Gestion du staff',
                    'Ajoutez ou modifiez un compté agent pour votre paroisse.'),
                s('#staff-form', '2. Formulaire',
                    'Identifiant de connexion, téléphone, rôle attribué (Admin ou Agent) et mot de passe.'),
                s('#staff-form button[type="submit"]', '3. Validation',
                    'En cas de modification, laissez le mot de passe vide pour le conserver.', 'bottom'),
            ]),
        },

        // ---- STAFF : liste ----
        {
            name: 'staff-list',
            when: () => path === '/staff/',
            steps: () => compact([
                s('main h1', '1. Personnel paroissial',
                    'Les comptes qui accèdent à l\'application pour cette paroisse.'),
                s('#staff-table table', '2. Tableau du personnel',
                    'Collaborateur (avec avatar), rôle / fonction, téléphone, accès (mot de passe masqué) et actions.'),
                s('#staff-table .fa-eye', '3. Affichage du mot de passe',
                    'L\'œil révèle temporairement le mot de passe — pratique pour la première connexion d\'un agent.', 'bottom'),
                s('#staff-table tr a[href*="edit"]', '4. Modification',
                    'L\'icône crayon ouvre le formulaire de modification du compte.', 'bottom'),
            ]),
        },

        // ---- MEMBRE : détail ----
        {
            name: 'member-detail',
            when: () => re('^/members/[0-9]+/$'),
            steps: () => compact([
                s('#member-profile', '1. Profil du membre',
                    'Initiale, nom complet, statut (Visiteur / Membre Actif), contact, genre, paroisse, date d\'inscription et total des présences.'),
                s('#member-journal', '2. Journal des activités',
                    'La chronologie de toutes les présences du membre : type de culte, thème, officiant, date et heure.'),
                s('main a[href*="attendance"]', '3. Noter une présence',
                    'Le bouton « Noter une présence » pré-remplit la recherche avec ce membre.', 'left'),
            ]),
        },

        // ---- MEMBRE : création ----
        {
            name: 'member-create',
            when: () => path.indexOf('/members/create') === 0,
            steps: () => compact([
                s('main .lg\\:col-span-4', '1. Informations',
                    'Rappel de l\'église et de la localisation du nouveau membre.'),
                s('#member-form', '2. Formulaire du membre',
                    'Identité, genre, téléphone (format +242 ou +33) et statut (Visiteur / Membre Actif).'),
                s('#member-form button[type="submit"]', '3. Enregistrer',
                    'Enregistrez le membre : il pourra ensuite noter ses présences et créer sa carte.'),
            ]),
        },

        // ---- MEMBRE : liste ----
        {
            name: 'member-list',
            when: () => path.indexOf('/members') === 0,
            steps: () => compact([
                s('main h1', '1. Membres',
                    'La base de tous les fidèles de la paroisse.'),
                s('#members-stats', '2. Indicateurs',
                    'Total des membres, Visiteurs et Membres Actifs.', 'bottom'),
                s('#members-filters', '3. Filtres de recherche',
                    'Recherchez par nom / prénom et filtrez par statut (Visiteur ou Membre Actif). Bouton « Filtrer », puis « Reset » pour repartir à zéro.', 'bottom'),
                s('#members-table table', '4. Tableau des membres',
                    'Chaque ligne : identité (avec date d\'inscription), genre, statut (badge), nombre de présences et le lien « Détails ».'),
                s('#members-table a[href*="members/"]', '5. Fiche du membre',
                    'Cliquez pour ouvrir le profil complet et le journal des présences.', 'bottom'),
            ]),
        },

        // ---- TABLEAU DE BORD (accueil) ----
        {
            name: 'home',
            when: () => path === '/',
            steps: () => compact([
                s('#home-header', '1. Tableau de bord',
                    'Vue d\'ensemble des activités de votre église avec accès rapide à Membres et Cultes.'),
                s('#home-stats', '2. Indicateurs clés',
                    'Total Membres, Visiteurs, Membres Actifs et Total Cultes.', 'bottom'),
                s('#home-quick', '3. Actions rapides',
                    'Nouveau Culte, Nouveau Membre, Noter Présence et Alertes : vos 4 actions les plus fréquentes.', 'bottom'),
                s('#home-overview', '4. Vue d\'ensemble',
                    'Le fonctionnement : la conversion des visiteurs en membres actifs et le suivi des cultes.'),
                s('#home-export', '5. Exporter les données',
                    'Téléchargez en Excel : Membres, Présences, Cultes ou Alertes.', 'bottom'),
            ]),
        },
    ];

    // ---------------------------------------------------------------
    //  ASSEMBLAGE DU TOUR
    // ---------------------------------------------------------------
    const buildSteps = () => {
        let steps = commonSteps();
        let guideMatched = false;

        // choisir le guide correspondant à la page courante
        for (const guide of guides) {
            if (guide.when()) {
                steps = steps.concat(guide.steps().filter(Boolean));
                guideMatched = true;
                break;
            }
        }

        // zone de contenu générique (page non couverte par un guide)
        if (!guideMatched) {
            const zone = $('main .max-w-7xl');
            if (zone) {
                steps.push({
                    element: zone,
                    popover: {
                        title: 'Zone de contenu',
                        description: 'C\'est ici que se déroule votre travail quotidien : formulaires, listes et rapports.',
                        side: 'top',
                    },
                });
            }
        }

        // dernier mot : le bouton d'aide lui-même
        steps.push(s('#tutorial-button', 'Bouton d\'aide',
            'Ce bouton réouvre ce tutoriel à tout moment depuis n\'importe quelle page.', 'top'));

        return steps.filter((x) => x && (typeof x.element === 'string' ? $(x.element) : x.element));
    };

    // ---------------------------------------------------------------
    //  INITIALISATION
    // ---------------------------------------------------------------
    window.addEventListener('DOMContentLoaded', function () {
        const btn = document.getElementById('tutorial-button');
        if (!btn) return;

        const steps = buildSteps();
        if (!steps.length) return;

        btn.classList.remove('hidden');
        btn.classList.add('inline-flex');

        btn.addEventListener('click', function () {
            if (!window.driver || !window.driver.js || typeof window.driver.js.driver !== 'function') {
                console.error('Driver.js non chargé');
                return;
            }

            const driver = window.driver.js.driver({
                showProgress: true,
                animate: true,
                allowClose: true,
                stagePadding: 8,
                overlayColor: '#050a18',
                nextBtnText: 'Suivant',
                prevBtnText: 'Précédent',
                doneBtnText: 'Terminer',
                closeBtnText: 'Fermer',
                progressText: '{{current}} / {{total}}',
                steps: steps,
            });

            driver.drive();
        });
    });
})();