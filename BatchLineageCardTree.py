import pygame
import sys

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 700, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Batch Lineage Card Tree Lab [Pygame]")
clock = pygame.time.Clock()

# Lineage Graph Nodes & Connections
raw_lots = [
    {"id": "Lot A-101 (Steel)", "pos": [100, 140], "selected": False},
    {"id": "Lot B-202 (Polymer)", "pos": [100, 260], "selected": False},
    {"id": "Lot C-303 (Alloy)", "pos": [100, 380], "selected": False}
]

finished_product = {"id": "Finished Assembly #9901", "pos": [540, 260]}

connected_lots = []

font = pygame.font.SysFont("Segoe UI", 15)
title_font = pygame.font.SysFont("Segoe UI", 18, bold=True)

running = True
while running:
    screen.fill((240, 244, 248)) # Light workspace background

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            # Check clicks on raw material lots
            for lot in raw_lots:
                bx, by = lot["pos"]
                if bx - 70 <= mx <= bx + 70 and by - 25 <= my <= by + 25:
                    lot["selected"] = not lot["selected"]
                    if lot["selected"] and lot not in connected_lots:
                        connected_lots.append(lot)
                    elif not lot["selected"] and lot in connected_lots:
                        connected_lots.remove(lot)

    # Draw Connector Lines from Raw Lots to Finished Product
    for lot in connected_lots:
        start_x, start_y = lot["pos"][0] + 70, lot["pos"][1]
        end_x, end_y = finished_product["pos"][0] - 80, finished_product["pos"][1]
        pygame.draw.line(screen, (59, 130, 246), (start_x, start_y), (end_x, end_y), 3)

    # Draw Raw Material Lot Cards
    for lot in raw_lots:
        bx, by = lot["pos"]
        card_col = (191, 219, 254) if lot["selected"] else (255, 255, 255)
        border_col = (37, 99, 235) if lot["selected"] else (148, 163, 184)
        
        pygame.draw.rect(screen, card_col, (bx - 70, by - 25, 140, 50), border_radius=6)
        pygame.draw.rect(screen, border_col, (bx - 70, by - 25, 140, 50), 2, border_radius=6)
        
        txt = font.render(lot["id"].split(" ")[0], True, (30, 41, 59))
        screen.blit(txt, (bx - 60, by - 10))

    # Draw Finished Product Card
    fx, fy = finished_product["pos"]
    pygame.draw.rect(screen, (209, 250, 229), (fx - 80, fy - 30, 160, 60), border_radius=6)
    pygame.draw.rect(screen, (16, 185, 129), (fx - 80, fy - 30, 160, 60), 2, border_radius=6)
    
    prod_txt = font.render("Finished Assembly", True, (6, 95, 70))
    screen.blit(prod_txt, (fx - 70, fy - 12))

    # UI HUD Readout
    title_surf = title_font.render("Batch Lineage Card Tree Traceability", True, (30, 41, 59))
    if len(connected_lots) == 3:
        status_surf = font.render("🎉 Complete traceability established! All raw material lots linked.", True, (16, 185, 129))
    else:
        status_surf = font.render(f"Linked Lots: {len(connected_lots)} / 3 (Click raw material cards to connect)", True, (100, 116, 139))

    screen.blit(title_surf, (16, 16))
    screen.blit(status_surf, (16, 44))

    pygame.display.flip()
    clock.tick(60)