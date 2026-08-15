import json

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import get_user_model, login, logout
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode

from .models import UserProfile

GOOGLE_FORM_URL = 'https://forms.gle/your-google-form-link'


def _is_auc_email(email):
    return bool(email) and email.lower().endswith('@aucegypt.edu')


def _ensure_user_profile(user):
    return UserProfile.objects.get_or_create(user=user)[0]


def _send_verification_email(request, user):
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)
    verification_url = request.build_absolute_uri(reverse('verify_auc_email', args=[uid, token]))
    send_mail(
        subject='Verify your AUC email',
        message=(
            'Use this link to verify your AUC email before requesting access to the Learning Factory machines:\n\n'
            f'{verification_url}\n\n'
            'If you did not request this, you can ignore this email.'
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )

    messages.info(request, 'A verification email was sent to your AUC address. Please click the link in that email to continue.')


def home(request):
    context = {
        'hero_image': {
            'eyebrow': 'Eltoukhy Learning Factory',
            'title': 'Hands-on learning that fills the room',
            'caption': '',
            'variant': '1',
        },
        'event_links': [
            {
                'kicker': 'Event 01',
                'title': 'Upcoming workshops',
                'description': 'Browse practical sessions, lab demos, and open trainings.',
                'href': '#events',
                'variant': '1',
            },
            {
                'kicker': 'Event 02',
                'title': 'Event calendar',
                'description': 'See the full schedule for talks, showcases, and meetups.',
                'href': '#events',
                'variant': '2',
            },
            {
                'kicker': 'Event 03',
                'title': 'Register interest',
                'description': 'Join the list for upcoming activities and centre announcements.',
                'href': '#events',
                'variant': '3',
            },
        ],
        'previous_projects': [
            {
                'title': 'Smart Lab Dashboard',
                'category': 'Data + systems',
                'description': 'A student-built dashboard for tracking equipment usage and session activity.',
            },
            {
                'title': 'Prototype Studio',
                'category': 'Fabrication',
                'description': 'Rapid prototyping work completed by the design and engineering team.',
            },
            {
                'title': 'Enterprise Pitch Lab',
                'category': 'Entrepreneurship',
                'description': 'Project showcase for learners presenting solutions to local partners.',
            },
            {
                'title': 'Renewable Systems Kit',
                'category': 'Applied learning',
                'description': 'A hands-on project focused on assembling and testing clean-energy modules.',
            },
        ],
        'hero_title': 'Learning Factory Center',
        'hero_text': 'A focused space for practical training, upskilling, and project-based learning.',
        'program_highlights': [
            'Career-ready technical training',
            'Hands-on workshops and labs',
            'Mentorship for learners and teams',
        ],
        'stats': [
            {'label': 'Programs', 'value': '12+'},
            {'label': 'Learners supported', 'value': '500+'},
            {'label': 'Project tracks', 'value': '8'},
        ],
    }
    return render(request, 'core/home.html', context)

def equipment(request):
    equipment_list = [
        {
            'slug': 'bambu-lab-x1-carbon',
            'name': 'Bambu Lab X1 Carbon',
            'technology': '3D Printing',
            'status': 'Available',
            'description': 'High-speed FDM printer designed for precision, reliability, and rapid iteration in product development.',
            'preview': [
                {'label': 'Printing method', 'value': 'FDM'},
                {'label': 'Build volume', 'value': '256 × 256 × 256 mm'},
                {'label': 'Materials', 'value': 'PLA, PETG, TPU, ABS, ASA, PVA'},
            ],
            'specs': [
                {'label': 'Printing method', 'value': 'Fused Deposition Modeling (FDM)'},
                {'label': 'Build volume', 'value': '256 × 256 × 256 mm³'},
                {'label': 'Available nozzles', 'value': '0.2 mm, 0.4 mm, 0.6 mm, 0.8 mm'},
                {'label': 'Max bed temperature', 'value': '110 °C'},
                {'label': 'Max nozzle temperature', 'value': '300 °C'},
                {'label': 'Max tool head speed', 'value': '500 mm/s'},
                {'label': 'Materials', 'value': 'PLA, PETG, TPU, ABS, ASA, PVA, PET, PA, PC, Carbon/Glass Fiber Reinforced Polymer'},
                {'label': 'Special features', 'value': 'Auto calibration, multi-color printing, CoreXY, 20000 mm/s² acceleration, AI inspection, first layer detection, spaghettification detection'},
            ],
        },
        {
            'slug': 'creality-cr-10-smart',
            'name': 'Creality CR-10 Smart',
            'technology': '3D Printing',
            'status': 'Available',
            'description': 'Open-frame FDM machine that supports dependable prototyping and accessible operational training.',
            'preview': [
                {'label': 'Printing method', 'value': 'FDM'},
                {'label': 'Machine size', 'value': '300 mm × 300 mm × 400 mm'},
                {'label': 'Materials', 'value': 'PLA, ABS, TPU'},
            ],
            'specs': [
                {'label': 'Printing method', 'value': 'Fused Deposition Modeling (FDM)'},
                {'label': 'Machine size', 'value': '300 mm × 300 mm × 400 mm'},
                {'label': 'Available nozzles', 'value': '0.4 mm, 0.6 mm, 0.8 mm'},
                {'label': 'Bed temperature', 'value': '<100 °C'},
                {'label': 'Nozzle temperature', 'value': '<260 °C'},
                {'label': 'Printing speed', 'value': '0–180 mm/s (60 mm/s recommended)'},
                {'label': 'Materials', 'value': 'PLA, PLA+ & TPU'},
            ],
        },
        {
            'slug': 'snapmaker-2-0-a350t',
            'name': 'Snapmaker 2.0 A350T',
            'technology': '3D Printing',
            'status': 'Available',
            'description': 'A compact multi-process platform for 3D printing, CNC work, and laser engraving in one workspace.',
            'preview': [
                {'label': 'System', 'value': '3-in-1'},
                {'label': 'Display', 'value': '5-inch touch screen'},
                {'label': 'Machine dimensions', 'value': '495 × 506 × 580 mm'},
            ],
            'specs': [
                {'label': 'General specs', 'value': '3D printing, CNC, and laser modules in one machine'},
                {'label': 'Display', 'value': '5-inch touch screen'},
                {'label': 'Machine dimensions', 'value': '495 × 506 × 580 mm'},
                {'label': 'Bed size', 'value': '320 mm × 335 mm × 310 mm'},
                {'label': '3D printing', 'value': 'Single extrusion'},
                {'label': 'Materials allowed', 'value': 'PLA & PLA+ (without enclosure)'},
                {'label': 'Laser cutting', 'value': 'Standard Laser Module (1.6 W)'},
                {'label': 'CNC', 'value': 'Standard CNC Module (50 W)'},
                {'label': 'Parameters', 'value': 'Max spindle speed: 12,000 RPM; Feed speed: 1000 mm/min, Step Down: 1mm'},
                {'label': 'Materials allowed', 'value': 'Wood, acrylic, PCB, carbon fiber sheet, jade, and more being tested'},
            ],
        },
        {
            'slug': 'snapmaker-artisan-3-in-1',
            'name': 'Snapmaker Artisan 3-in-1',
            'technology': '3D Printing',
            'status': 'Training required',
            'description': 'Advanced all-in-one fabrication unit for educational experimentation, prototyping, and polished design work.',
            'preview': [
                {'label': 'Display', 'value': '7-inch touch screen'},
                {'label': 'Machine dimensions', 'value': '580 mm × 620 mm × 634 mm'},
                {'label': 'Materials', 'value': 'PLA, PLA+, flexible PLA, ABS & TPU'},
            ],
            'specs': [
                {'label': 'Display', 'value': '7-inch touch screen'},
                {'label': 'Machine dimensions', 'value': '580 mm × 620 mm × 634 mm'},
                {'label': 'Enclosure', 'value': 'Enclosure included (665 mm × 943 mm × 705 mm)'},
                {'label': '3D printing', 'value': 'Single extrusion; Dual extrusion'},
                {'label': 'Materials allowed', 'value': 'PLA, PLA+, flexible PLA, ABS & TPU'},
                {'label': 'Laser cutting', 'value': 'Standard Laser Module (10 W)'},
                {'label': 'Features', 'value': 'Auto focus, overheat detection, camera capture'},
                {'label': 'CNC', 'value': 'Standard CNC Module (200 W)'},
                {'label': 'Parameters', 'value': 'Max spindle speed: 18,000 RPM; Feed Speed: 3000 mm/min, Step Down: 2mm'},
            ],
        },
        {
            'slug': 'three-cuts-1410-laser-engraver',
            'name': 'Three Cuts 1410 Laser Engraver',
            'technology': 'Laser Cutting',
            'status': 'Available',
            'description': 'Laser cutter for precision engraving and material processing in workshop projects and educational tasks.',
            'preview': [
                {'label': 'Laser technology', 'value': 'CO₂'},
                {'label': 'Bed size', 'value': '1400 mm × 1000 mm'},
                {'label': 'Power', 'value': '150 W'},
            ],
            'specs': [
                {'label': 'Laser technology', 'value': 'CO₂'},
                {'label': 'Bed size', 'value': '1400 mm × 1000 mm'},
                {'label': 'Laser tube power', 'value': '150 Watt'},
                {'label': 'Cutting & engraving', 'value': 'Wood, Plywood, Cork, MDF, Organic board, Mat board, Acrylic, Fiber Glass, Plastic, Vinyl, ABS, PVC, Carpet, Rubber, Cloth, Fabric, and Leather'},
                {'label': 'Engraving only', 'value': 'Glass, Crystal, Marble, Ceramic, Tile, Anodized Aluminum, and Painted metals'},
                {'label': 'Sequence number', 'value': '191375'},
            ],
        },
    ]

    context = {
        'equipment': equipment_list,
        'equipment_json': json.dumps(equipment_list),
        'technology_filters': ['All', '3D Printing', 'Laser Cutting'],
    }
    return render(request, 'core/equipment.html', context)


def auc_login(request):
    if request.method == 'POST':
        email = (request.POST.get('email') or '').strip().lower()

        if not _is_auc_email(email):
            messages.error(request, 'Please use your AUC email address ending in @aucegypt.edu.')
            return render(request, 'core/login.html', {'email': email})

        user_model = get_user_model()
        user, created = user_model.objects.get_or_create(
            username=email,
            defaults={'email': email, 'first_name': email.split('@')[0]},
        )

        if user.email != email:
            user.email = email
            user.save(update_fields=['email'])

        profile = _ensure_user_profile(user)
        if profile.is_auc_verified:
            user.backend = 'django.contrib.auth.backends.ModelBackend'
            login(request, user)
            messages.success(request, 'You are now signed in with your verified AUC account.')
            return redirect('home')

        _send_verification_email(request, user)
        return render(request, 'core/login.html', {'verification_sent': True, 'email': email})

    return render(request, 'core/login.html')


def verify_auc_email(request, uidb64, token):
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = get_user_model().objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, get_user_model().DoesNotExist):
        user = None

    if user is not None and default_token_generator.check_token(user, token):
        profile = _ensure_user_profile(user)
        profile.is_auc_verified = True
        profile.email_verified_at = timezone.now()
        profile.save(update_fields=['is_auc_verified', 'email_verified_at'])
        user.backend = 'django.contrib.auth.backends.ModelBackend'
        login(request, user)
        messages.success(request, 'Your AUC email was verified successfully. You can now request machine access.')
        return redirect('home')

    messages.error(request, 'This verification link is invalid or expired.')
    return redirect('login')


def auc_logout(request):
    logout(request)
    return redirect('home')

def students(request):
    context = {
        'page_hero': {
            'eyebrow': 'Students',
            'title': 'Welcome, students',
            'subtitle': 'A practical guide to using the Learning Factory for classes, personal projects, and team work.',
            'summary': 'This page collects the essential information students need to get in, get trained, and get building.',
        },
        'access_cards': [
            {
                'title': 'Who can use the space',
                'body': 'Current students, faculty, and staff can participate as long as their work follows the center guidelines.',
            },
            {
                'title': 'What you can make',
                'body': 'Course assignments, personal prototypes, and team projects are all welcome when they fit the rules for safe use.',
            },
            {
                'title': 'Priority during busy periods',
                'body': 'When demand is high, coursework and capstone-connected projects get first priority for tools and assistance.',
            },
        ],
        'student_actions': [
            {
                'title': 'Get trained',
                'body': 'Complete the required safety and equipment training before using the facility.',
                'href': '#training',
            },
            {
                'title': 'Check equipment',
                'body': 'See the machines, lab areas, and support tools available for your project.',
                'href': '#equipment',
            },
            {
                'title': 'Forms and legal',
                'body': 'Review the policies, approvals, and required documents before you begin.',
                'href': '#forms',
            },
        ],
        'training_steps': [
            'Complete the basic orientation.',
            'Finish any area-specific safety training.',
            'Book time in the relevant work zone.',
            'Ask staff for help when the setup is new.',
        ],
        'equipment_cards': [
            {
                'name': 'Wood and fabrication',
                'note': 'For prototyping, cutting, joining, and form-making.',
            },
            {
                'name': 'Digital tools',
                'note': 'Use design software, electronics benches, and build stations.',
            },
            {
                'name': 'Shared makerspace',
                'note': 'A flexible area for team collaboration, testing, and iteration.',
            },
        ],
        'program_support': [
            {
                'title': 'Capstone',
                'body': 'Support for senior design teams working on real engineering challenges and client-based work.',
            },
            {
                'title': 'EDSGN 100',
                'body': 'Introductory project work for first-year students learning how to design and build together.',
            },
            {
                'title': 'Micro-credentials',
                'body': 'Short skill pathways that help you build confidence with tools, methods, and safety.',
            },
        ],
        'mission_cards': [
            {
                'title': 'What we do',
                'body': 'We help students turn ideas into prototypes, prototypes into evidence, and evidence into stronger outcomes.',
            },
            {
                'title': 'Why it matters',
                'body': 'The center connects learning, teaching, and industry-style practice in one collaborative environment.',
            },
        ],
    }
    return render(request, 'core/students.html', context)


def about(request):
    context = {
        'hero': {
            'eyebrow': 'About',
            'title': 'Eltoukhy Learning Factory',
            'subtitle': 'A hands-on center where students, faculty, and staff learn by building together.',
            'summary': 'We support engineering education through practical making, guided training, shared facilities, and collaborative project work.',
        },
        'introduction_points': [
            'We are a collaborative learning and prototyping space focused on student growth.',
            'Our work connects classroom learning to real fabrication, testing, and iteration.',
            'We support teams, clubs, classes, and project-based experiences across the college.',
        ],
        'faculty_members': [
            {'name': 'Eng. Dina Atef', 'role': 'Director', 'focus': 'Academic leadership, partnerships, and center strategy.'},
            {'name': 'Dr. Salah Al-Agha', 'role': 'Faculty Lead', 'focus': 'Student projects, curriculum support, and design mentoring.'},
            {'name': 'Eng. Hatem', 'role': 'Operations Support', 'focus': 'Lab coordination, tools, and day-to-day support.'},
        ],
        'facilities': [
            {
                'title': 'Makerspace',
                'body': 'Flexible build and test area for student teams and prototyping sessions.',
            },
            {
                'title': 'Fabrication shops',
                'body': 'Wood, metal, and other guided work areas for structured manufacturing tasks.',
            },
            {
                'title': 'Digital and electronics zones',
                'body': 'Stations for circuit work, design software, and hands-on experimentation.',
            },
            {
                'title': 'Collaboration rooms',
                'body': 'Spaces for team reviews, planning, faculty meetings, and client conversations.',
            },
        ],
        'hours': [
            {'day': 'Sunday - Thursday', 'time': '8:00 AM - 8:00 PM'},
            {'day': 'Friday', 'time': 'Closed or limited access'},
            {'day': 'Saturday', 'time': 'By announcement / special sessions'},
        ],
        'tas': [
            {
                'name': 'Lab TAs',
                'body': 'Support students with equipment setup, workshop guidance, and facility questions.',
            },
            {
                'name': 'Design TAs',
                'body': 'Help teams refine prototypes, prepare presentations, and solve early-stage build issues.',
            },
            {
                'name': 'Shop assistants',
                'body': 'Guide safe tool use, monitor processes, and keep work areas organized and ready.',
            },
        ],
        'training': [
            'Start with the center orientation and safety briefing.',
            'Complete any required training for the specific area you will use.',
            'Follow all posted rules, machine instructions, and staff guidance.',
            'Return for refresher sessions when you start a new tool or process.',
        ],
        'contact': {
            'email': 'lf@aucegypt.edu',
            'phone': '+20 2 0000 0000',
            'location': 'School of Sciences and Engineering, AUC New Cairo Campus, Egypt',
        },
    }
    return render(request, 'core/about.html', context)