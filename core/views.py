from django.shortcuts import render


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
            {'name': 'Dr. ', 'role': 'Director', 'focus': 'Academic leadership, partnerships, and center strategy.'},
            {'name': 'Dr. ', 'role': 'Faculty Lead', 'focus': 'Student projects, curriculum support, and design mentoring.'},
            {'name': 'Dr. ', 'role': 'Training Lead', 'focus': 'Safety, workshops, and shop-specific learning pathways.'},
            {'name': 'Eng. ', 'role': 'Operations Support', 'focus': 'Lab coordination, tools, and day-to-day support.'},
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
            'email': 'learningfactory@example.edu',
            'phone': '+20 2 0000 0000',
            'location': 'Engineering Design and Innovation Building, West Campus',
        },
    }
    return render(request, 'core/about.html', context)