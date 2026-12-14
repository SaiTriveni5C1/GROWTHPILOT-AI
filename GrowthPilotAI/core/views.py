
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Lead
from .forms import LeadForm
from .models import FollowUp
from .forms import FollowUpForm
from .models import SocialPost
from .social_forms import SocialPostForm
from django.db.models import Count
from .content_forms import ContentMarketingForm
from .campaign_forms import CampaignGeneratorForm
from django.shortcuts import render, redirect, get_object_or_404
from .models import SocialPost
from .social_forms import SocialPostForm
def dashboard(request):
    return render(request, 'core/dashboard.html')


def lead_list(request):
    leads = Lead.objects.all().order_by('-created_at')
    return render(request, 'core/leads.html', {'leads': leads})


def add_lead(request):
    if request.method == 'POST':
        form = LeadForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lead_list')
    else:
        form = LeadForm()

    return render(request, 'core/lead_form.html', {
        'form': form,
        'page_title': 'Add New Lead'
    })


def edit_lead(request, lead_id):
    lead = get_object_or_404(Lead, id=lead_id)

    if request.method == 'POST':
        form = LeadForm(request.POST, instance=lead)
        if form.is_valid():
            form.save()
            return redirect('lead_list')
    else:
        form = LeadForm(instance=lead)

    return render(request, 'core/lead_form.html', {
        'form': form,
        'page_title': 'Edit Lead'
    })


@require_POST
def delete_lead(request, lead_id):
    lead = get_object_or_404(Lead, id=lead_id)
    lead.delete()
    return redirect('lead_list')

def followup_list(request):
    followups = FollowUp.objects.select_related('lead').order_by(
        'follow_up_date'
    )

    return render(
        request,
        'core/followups.html',
        {'followups': followups}
    )


def add_followup(request):
    if request.method == 'POST':
        form = FollowUpForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('followup_list')
    else:
        form = FollowUpForm()

    return render(
        request,
        'core/followup_form.html',
        {'form': form}
    )


@require_POST
def complete_followup(request, followup_id):
    followup = get_object_or_404(FollowUp, id=followup_id)
    followup.status = 'Completed'
    followup.save()

    return redirect('followup_list')


@require_POST
def delete_followup(request, followup_id):
    followup = get_object_or_404(FollowUp, id=followup_id)
    followup.delete()

    return redirect('followup_list')

def analytics_dashboard(request):
    total_leads = Lead.objects.count()

    converted_leads = Lead.objects.filter(
        status='Converted'
    ).count()

    pending_followups = FollowUp.objects.filter(
        status='Pending'
    ).count()

    completed_followups = FollowUp.objects.filter(
        status='Completed'
    ).count()

    total_posts = SocialPost.objects.count()

    conversion_rate = (
        round((converted_leads / total_leads) * 100, 1)
        if total_leads > 0 else 0
    )

    lead_status_data = list(
        Lead.objects.values('status')
        .annotate(total=Count('id'))
        .order_by('status')
    )

    platform_data = list(
        SocialPost.objects.values('platform')
        .annotate(total=Count('id'))
        .order_by('platform')
    )

    context = {
        'total_leads': total_leads,
        'converted_leads': converted_leads,
        'pending_followups': pending_followups,
        'completed_followups': completed_followups,
        'total_posts': total_posts,
        'conversion_rate': conversion_rate,
        'lead_status_data': lead_status_data,
        'platform_data': platform_data,
    }

    return render(request, 'core/analytics.html', context)
def lead_scoring(request):
    leads = Lead.objects.all()

    status_points = {
        'New': 10,
        'Contacted': 20,
        'Interested': 40,
        'Converted': 50,
        'Lost': 0,
    }

    source_points = {
        'referral': 30,
        'website': 25,
        'social media': 20,
        'advertisement': 15,
    }

    scored_leads = []

    for lead in leads:
        score = status_points.get(lead.status, 10)

        source = lead.source.strip().lower()
        score += source_points.get(source, 10)

        score = min(score, 100)

        if score >= 70:
            category = 'Hot'
        elif score >= 40:
            category = 'Warm'
        else:
            category = 'Cold'

        scored_leads.append({
            'lead': lead,
            'score': score,
            'category': category,
        })

    scored_leads.sort(
        key=lambda item: item['score'],
        reverse=True
    )

    return render(
        request,
        'core/lead_scoring.html',
        {'scored_leads': scored_leads}
    )

def content_assistant(request):

    generated_content = None
    form = ContentMarketingForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():

        business = form.cleaned_data['business_name']
        product = form.cleaned_data['product']
        audience = form.cleaned_data['audience']
        platform = form.cleaned_data['platform']
        tone = form.cleaned_data['tone']
        goal = form.cleaned_data['goal']

        if goal == 'Brand Awareness':
            message = (
                f"Discover {business}! We are passionate about "
                f"bringing you {product}. "
                f"Connect with us and learn how we can make a "
                f"difference for {audience}."
            )

        elif goal == 'Product Promotion':
            message = (
                f"Introducing {product} from {business}! "
                f"Designed with {audience} in mind. "
                f"Explore what makes our offering special today."
            )

        elif goal == 'Generate Leads':
            message = (
                f"Are you looking for {product}? "
                f"{business} is here to help {audience}. "
                f"Get in touch with us to learn more!"
            )

        else:
            message = (
                f"We want to hear from you! "
                f"Tell us what you think about {product}. "
                f"Join the conversation with {business} "
                f"and share your ideas."
            )

        if tone == 'Professional':
            opening = f"Discover the value of {product}."
        elif tone == 'Friendly':
            opening = f"Hello everyone! Let's talk about {product}."
        elif tone == 'Creative':
            opening = f"✨ Something exciting is here: {product}!"
        else:
            opening = f"Don't miss the opportunity to explore {product}!"

        hashtags = (
            f"#{business.replace(' ', '')} "
            f"#{product.replace(' ', '')} "
            f"#{platform} #BusinessGrowth"
        )

        generated_content = (
            f"{opening}\n\n"
            f"{message}\n\n"
            f"{hashtags}"
        )

    return render(
        request,
        'core/content_assistant.html',
        {
            'form': form,
            'generated_content': generated_content,
        }
        
    )

def campaign_generator(request):

    generated_campaign = None
    form = CampaignGeneratorForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():

        business = form.cleaned_data['business_name']
        product = form.cleaned_data['product']
        audience = form.cleaned_data['audience']
        goal = form.cleaned_data['goal']
        budget = form.cleaned_data['budget']
        duration = form.cleaned_data['duration']
        platform = form.cleaned_data['platform']

        if goal == 'Brand Awareness':
            strategy = (
                f"Build awareness for {business} by sharing "
                f"informative posts, brand stories and product "
                f"highlights for {audience}."
            )
            call_to_action = "Follow our page and discover more!"

        elif goal == 'Lead Generation':
            strategy = (
                f"Attract potential customers interested in "
                f"{product}. Share useful information and invite "
                f"{audience} to contact {business}."
            )
            call_to_action = "Contact us today to learn more!"

        elif goal == 'Sales':
            strategy = (
                f"Promote {product} through product highlights, "
                f"customer benefits and special promotional offers "
                f"for {audience}."
            )
            call_to_action = "Explore our offering today!"

        else:
            strategy = (
                f"Increase interaction by asking questions, "
                f"sharing useful tips and encouraging {audience} "
                f"to participate in discussions about {product}."
            )
            call_to_action = "Share your thoughts with us!"

        # Budget allocation
        content_budget = budget * 0.30
        promotion_budget = budget * 0.50
        research_budget = budget * 0.20

        # Campaign schedule
        if duration <= 7:
            schedule = [
                "Day 1: Introduce the campaign and product.",
                "Day 2-3: Share product benefits and useful information.",
                "Day 4-5: Publish promotional content.",
                "Final days: Share a reminder and review results.",
            ]

        elif duration <= 30:
            schedule = [
                "Week 1: Introduce the brand and campaign.",
                "Week 2: Publish educational and product content.",
                "Week 3: Run promotional activities and engagement posts.",
                "Final week: Share reminders and evaluate results.",
            ]

        else:
            schedule = [
                "Phase 1: Research the audience and introduce the campaign.",
                "Phase 2: Publish educational and brand awareness content.",
                "Phase 3: Run promotional activities.",
                "Final phase: Review performance and improve the campaign.",
            ]

        generated_campaign = {
            'business': business,
            'product': product,
            'audience': audience,
            'goal': goal,
            'budget': budget,
            'duration': duration,
            'platform': platform,
            'strategy': strategy,
            'call_to_action': call_to_action,
            'content_budget': content_budget,
            'promotion_budget': promotion_budget,
            'research_budget': research_budget,
            'schedule': schedule,
        }

    return render(
        request,
        'core/campaign_generator.html',
        {
            'form': form,
            'generated_campaign': generated_campaign,
        }
    )

from .models import Lead, FollowUp, SocialPost


def intelligence_hub(request):
    total_leads = Lead.objects.count()
    converted_leads = Lead.objects.filter(status="Converted").count()
    interested_leads = Lead.objects.filter(status="Interested").count()
    pending_followups = FollowUp.objects.filter(status="Pending").count()
    completed_followups = FollowUp.objects.filter(status="Completed").count()
    total_posts = SocialPost.objects.count()

    conversion_rate = (
        round((converted_leads / total_leads) * 100, 2)
        if total_leads else 0
    )

    recommendations = []

    if total_leads == 0:
        recommendations.append(
            "Start adding business leads to unlock personalized insights."
        )

    if total_leads > 0 and conversion_rate < 20:
        recommendations.append(
            "Your conversion rate needs attention. Improve lead engagement and follow-up strategies."
        )

    if pending_followups > 0:
        recommendations.append(
            f"You have {pending_followups} pending follow-ups. Prioritize these leads."
        )

    if interested_leads > 0:
        recommendations.append(
            f"You have {interested_leads} interested leads. Contact them with personalized offers."
        )

    if total_posts < 5:
        recommendations.append(
            "Increase your social media content activity by planning more posts."
        )

    if completed_followups > pending_followups:
        recommendations.append(
            "Great follow-up consistency. Continue maintaining customer engagement."
        )

    if not recommendations:
        recommendations.append(
            "Your business activity looks stable. Continue monitoring your growth."
        )

    context = {
        "total_leads": total_leads,
        "converted_leads": converted_leads,
        "interested_leads": interested_leads,
        "pending_followups": pending_followups,
        "completed_followups": completed_followups,
        "total_posts": total_posts,
        "conversion_rate": conversion_rate,
        "recommendations": recommendations,
    }

    return render(request, "core/intelligence_hub.html", context)
# SOCIAL MEDIA CONTENT PLANNER

def social_post_list(request):
    posts = SocialPost.objects.all().order_by('-created_at')

    return render(request, 'core/social_posts.html', {
        'posts': posts
    })


def add_social_post(request):
    if request.method == 'POST':
        form = SocialPostForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('social_post_list')
    else:
        form = SocialPostForm()

    return render(request, 'core/social_post_form.html', {
        'form': form
    })


def delete_social_post(request, post_id):
    post = get_object_or_404(SocialPost, id=post_id)

    if request.method == 'POST':
        post.delete()

    return redirect('social_post_list')


def publish_social_post(request, post_id):
    post = get_object_or_404(SocialPost, id=post_id)
    post.status = 'Published'
    post.save()

    return redirect('social_post_list')

