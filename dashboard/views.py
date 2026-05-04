from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.utils.timezone import now
from tasks.models import Task

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard(request):
    user = request.user

  
    if user.role == 'admin':
        tasks = Task.objects.filter(project__members=user)
    else:
        tasks = Task.objects.filter(assigned_to=user)

    total = tasks.count()
    completed = tasks.filter(status='done').count()
    pending = tasks.filter(status='todo').count()
    in_progress = tasks.filter(status='in_progress').count()
    overdue = tasks.filter(due_date__lt=now().date(), status__in=['todo', 'in_progress']).count()

    return Response({
        "total_tasks": total,
        "completed_tasks": completed,
        "pending_tasks": pending,
        "in_progress_tasks": in_progress,
        "overdue_tasks": overdue,
    })