.class public final Lcom/uninsta/ScrollControlEntry;
.super Ljava/lang/Object;
.source "ScrollControlEntry.java"

# direct methods
.method public constructor <init>()V
    .registers 1

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

# ---------------------------------------------------------------------------
# Inserts the Scroll Control row into the main Settings screen.
#
# The settings list is a list of LX/0l6t sections.  Each section has an id
# (A00), a title (A02) and a list of rows (A04).  The root settings screen
# contains the section id HOW_YOU_USE_INSTAGRAM.  The row is appended to the
# last non-empty section before that section, so it appears immediately above
# the "How you use Instagram" heading as a normal settings row.
#
# Rows are LX/0l7H (NavigationRowUiState) objects.  They are later converted
# into the Compose row elements by Instagram's own settings code.
# ---------------------------------------------------------------------------
.method public static inject(LX/0caK;LX/02b8;)LX/02b8;
    .registers 16

    if-eqz p1, :return_original

    new-instance v1, Ljava/util/ArrayList;
    invoke-direct {v1}, Ljava/util/ArrayList;-><init>()V

    invoke-interface {p1}, Ljava/util/List;->iterator()Ljava/util/Iterator;
    move-result-object v2

    :loop_copy_sections
    invoke-interface {v2}, Ljava/util/Iterator;->hasNext()Z
    move-result v3

    if-eqz v3, :copy_sections_done

    invoke-interface {v2}, Ljava/util/Iterator;->next()Ljava/lang/Object;
    move-result-object v3

    invoke-virtual {v1, v3}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    goto :loop_copy_sections

    :copy_sections_done
    const/4 v2, -0x1
    const/4 v3, 0x0
    invoke-virtual {v1}, Ljava/util/ArrayList;->size()I
    move-result v4

    :loop_find_section
    if-ge v3, v4, :find_section_done

    invoke-virtual {v1, v3}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;
    move-result-object v5

    check-cast v5, LX/0l6t;

    if-eqz v5, :next_section

    iget-object v6, v5, LX/0l6t;->A00:LX/1efe;

    if-eqz v6, :next_section

    invoke-static {v6}, Ljava/lang/String;->valueOf(Ljava/lang/Object;)Ljava/lang/String;
    move-result-object v6

    const-string v7, "HOW_YOU_USE_INSTAGRAM"

    invoke-virtual {v7, v6}, Ljava/lang/String;->equalsIgnoreCase(Ljava/lang/String;)Z
    move-result v6

    if-nez v6, :found_target

    :next_section
    add-int/lit8 v3, v3, 0x1
    goto :loop_find_section

    :found_target
    move v2, v3

    :find_section_done
    if-ltz v2, :return_original

    # Find the last non-empty section before the How-you-use-Instagram section.
    add-int/lit8 v3, v2, -0x1

    :loop_find_previous
    if-ltz v3, :return_original

    invoke-virtual {v1, v3}, Ljava/util/ArrayList;->get(I)Ljava/lang/Object;
    move-result-object v5

    check-cast v5, LX/0l6t;

    if-eqz v5, :previous_next

    iget-object v6, v5, LX/0l6t;->A04:LX/02b8;

    if-eqz v6, :previous_next

    invoke-interface {v6}, Ljava/util/List;->isEmpty()Z
    move-result v7

    if-nez v7, :previous_next

    goto :previous_found

    :previous_next
    add-int/lit8 v3, v3, -0x1
    goto :loop_find_previous

    :previous_found
    # Find a native navigation row to use as a template, and avoid duplicates.
    const/4 v8, 0x0

    invoke-interface {v6}, Ljava/util/List;->iterator()Ljava/util/Iterator;
    move-result-object v7

    :loop_scan_children
    invoke-interface {v7}, Ljava/util/Iterator;->hasNext()Z
    move-result v9

    if-eqz v9, :scan_children_done

    invoke-interface {v7}, Ljava/util/Iterator;->next()Ljava/lang/Object;
    move-result-object v9

    instance-of v10, v9, LX/0l7H;

    if-eqz v10, :scan_next_child

    check-cast v9, LX/0l7H;

    iget-object v10, v9, LX/0l7H;->A02:LX/1efd;

    instance-of v11, v10, Lcom/uninsta/ScrollControlKey;

    if-eqz v11, :scan_not_duplicate

    goto :return_original

    :scan_not_duplicate
    move-object v8, v9

    :scan_next_child
    goto :loop_scan_children

    :scan_children_done
    if-eqz v8, :return_original

    invoke-static {v8}, Lcom/uninsta/ScrollControlEntry;->makeRow(LX/0l7H;)LX/0l7H;
    move-result-object v9

    # Copy the section's existing children and append the new row.
    new-instance v7, Ljava/util/ArrayList;
    invoke-direct {v7}, Ljava/util/ArrayList;-><init>()V

    invoke-interface {v6}, Ljava/util/List;->iterator()Ljava/util/Iterator;
    move-result-object v10

    :loop_copy_children
    invoke-interface {v10}, Ljava/util/Iterator;->hasNext()Z
    move-result v11

    if-eqz v11, :copy_children_done

    invoke-interface {v10}, Ljava/util/Iterator;->next()Ljava/lang/Object;
    move-result-object v11

    invoke-virtual {v7, v11}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    goto :loop_copy_children

    :copy_children_done
    invoke-virtual {v7, v9}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    invoke-static {v7}, LX/02b7;->A00(Ljava/lang/Iterable;)LX/02b8;
    move-result-object v9

    # Rebuild the section with the enlarged child list.
    move-object v12, v5

    new-instance v4, LX/0l6t;

    iget-object v5, v12, LX/0l6t;->A00:LX/1efe;
    iget-object v6, v12, LX/0l6t;->A02:Lcom/instagram/settings2/core/model/FbtModel;
    iget-object v7, v12, LX/0l6t;->A01:Lcom/instagram/settings2/core/model/FbtModel;
    iget-object v8, v12, LX/0l6t;->A03:LX/1P3q;
    iget-object v10, v12, LX/0l6t;->A05:LX/02b8;
    iget-boolean v11, v12, LX/0l6t;->A06:Z

    invoke-direct/range {v4 .. v11}, LX/0l6t;-><init>(LX/1efe;Lcom/instagram/settings2/core/model/FbtModel;Lcom/instagram/settings2/core/model/FbtModel;LX/1P3q;LX/02b8;LX/02b8;Z)V

    invoke-virtual {v1, v3, v4}, Ljava/util/ArrayList;->set(ILjava/lang/Object;)Ljava/lang/Object;

    invoke-static {v1}, LX/02b7;->A00(Ljava/lang/Iterable;)LX/02b8;
    move-result-object v0

    return-object v0

    :return_original
    return-object p1
.end method

# ---------------------------------------------------------------------------
# Called at the start of the settings-screen composable.  The visible screen
# may be restored from a cached/priority UI state, so injecting only while the
# content state is first constructed is not sufficient.  This mutates the
# normal sections state (LX/0m74) in place before the composable derives its
# lists.  The inject() method is idempotent, so repeated compositions are safe.
# ---------------------------------------------------------------------------
.method public static injectState(LX/0m7X;)V
    .registers 5

    if-eqz p0, :return

    iget-object v0, p0, LX/0m7X;->A03:LX/114j;

    instance-of v1, v0, LX/0m74;

    if-eqz v1, :return

    check-cast v0, LX/0m74;

    iget-object v1, v0, LX/0m74;->A00:LX/02b8;

    const/4 v2, 0x0

    invoke-static {v2, v1}, Lcom/uninsta/ScrollControlEntry;->inject(LX/0caK;LX/02b8;)LX/02b8;

    move-result-object v1

    iput-object v1, v0, LX/0m74;->A00:LX/02b8;

    :return
    return-void
.end method

# ---------------------------------------------------------------------------
# Rebuilds a native navigation row with our title, subtitle and icon.  The
# badge, cell type and destination are taken from an existing settings row so
# all of Instagram's private model types remain valid.
# ---------------------------------------------------------------------------
.method public static makeRow(LX/0l7H;)LX/0l7H;
    .registers 16

    new-instance v0, LX/0l7H;

    iget-object v1, p0, LX/0l7H;->A00:LX/1PP8;
    iget-object v2, p0, LX/0l7H;->A01:LX/0O0s;
    iget-object v4, p0, LX/0l7H;->A03:LX/0W2T;
    iget-object v9, p0, LX/0l7H;->A08:LX/15a6;

    new-instance v3, Lcom/uninsta/ScrollControlKey;
    invoke-direct {v3}, Lcom/uninsta/ScrollControlKey;-><init>()V

    new-instance v11, Lcom/instagram/settings2/core/model/FbtModelSource$Literal;
    const-string v12, "Scroll Control"
    invoke-direct {v11, v12}, Lcom/instagram/settings2/core/model/FbtModelSource$Literal;-><init>(Ljava/lang/String;)V

    const/4 v12, 0x0
    new-instance v5, Lcom/instagram/settings2/core/model/FbtModel;
    invoke-direct {v5, v11, v12}, Lcom/instagram/settings2/core/model/FbtModel;-><init>(Lcom/instagram/settings2/core/model/FbtModelSource;LX/02b8;)V

    const/4 v6, 0x0

    new-instance v11, Lcom/instagram/settings2/core/model/FbtModelSource$Literal;
    const-string v12, "Reels browsing and feed"
    invoke-direct {v11, v12}, Lcom/instagram/settings2/core/model/FbtModelSource$Literal;-><init>(Ljava/lang/String;)V

    const/4 v12, 0x0
    new-instance v7, Lcom/instagram/settings2/core/model/FbtModel;
    invoke-direct {v7, v11, v12}, Lcom/instagram/settings2/core/model/FbtModel;-><init>(Lcom/instagram/settings2/core/model/FbtModelSource;LX/02b8;)V

    const/4 v8, 0x0

    const v10, 0x7f081415

    invoke-static {v10}, Ljava/lang/Integer;->valueOf(I)Ljava/lang/Integer;
    move-result-object v10

    const/4 v11, 0x1
    const/4 v12, 0x0
    const/4 v13, 0x0
    const/4 v14, 0x0

    invoke-direct/range {v0 .. v14}, LX/0l7H;-><init>(LX/1PP8;LX/0O0s;LX/1efd;LX/0W2T;Lcom/instagram/settings2/core/model/FbtModel;Lcom/instagram/settings2/core/model/FbtModel;Lcom/instagram/settings2/core/model/FbtModel;Lcom/instagram/settings2/core/model/FbtModel;LX/15a6;Ljava/lang/Integer;ZZZZ)V

    return-object v0
.end method

# ---------------------------------------------------------------------------
# Used by the Compose row click handlers.  The private id object identifies
# the row without relying on visible text or list positions.
# ---------------------------------------------------------------------------
.method public static isOurRow(LX/1E0J;)Z
    .registers 2

    if-eqz p0, :not_ours

    iget-object v0, p0, LX/1E0J;->A00:LX/0Jlb;

    instance-of v0, v0, Lcom/uninsta/ScrollControlKey;

    return v0

    :not_ours
    const/4 v0, 0x0

    return v0
.end method

.method public static isOurRow(LX/0l7H;)Z
    .registers 2

    if-eqz p0, :not_ours

    iget-object v0, p0, LX/0l7H;->A02:LX/1efd;

    instance-of v0, v0, Lcom/uninsta/ScrollControlKey;

    return v0

    :not_ours
    const/4 v0, 0x0

    return v0
.end method
