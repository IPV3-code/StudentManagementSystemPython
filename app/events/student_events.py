from dataclasses import dataclass


@dataclass(frozen=True)
class StudentCreatedEvent:
    student_name: str
