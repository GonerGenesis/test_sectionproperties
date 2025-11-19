#!/usr/bin/env python3
"""Quick test script to verify sectionproperties is working"""

from sectionproperties.pre.library import rectangular_section
from sectionproperties.analysis import Section

print("Testing sectionproperties library...")
print("-" * 50)

# Create a simple rectangular section
geometry = rectangular_section(d=200, b=100)
geometry.create_mesh(mesh_sizes=[10])

# Create and analyze
section = Section(geometry)
section.calculate_geometric_properties()

# Display results
print(f"✓ Rectangular section (100mm × 200mm)")
print(f"  Area: {section.get_area():.2f} mm²")
print(f"  Ixx: {section.get_ic()[0]:.2f} mm⁴")
print(f"  Iyy: {section.get_ic()[1]:.2f} mm⁴")
print("-" * 50)
print("✓ sectionproperties is working correctly!")
