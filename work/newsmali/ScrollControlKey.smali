.class public final Lcom/uninsta/ScrollControlKey;
.super Ljava/lang/Object;
.source "ScrollControlKey.java"

# interfaces
.implements LX/0Jlb;
.implements LX/1efd;


# direct methods
.method public constructor <init>()V
    .registers 1

    invoke-direct {p0}, Ljava/lang/Object;-><init>()V

    return-void
.end method

.method public final CUe()Ljava/lang/String;
    .registers 2

    const-string v0, "uninsta_scroll_control"

    return-object v0
.end method

.method public final equals(Ljava/lang/Object;)Z
    .registers 3

    instance-of v0, p1, Lcom/uninsta/ScrollControlKey;

    return v0
.end method

.method public final hashCode()I
    .registers 2

    const v0, 0x5c0a1

    return v0
.end method

.method public final toString()Ljava/lang/String;
    .registers 2

    const-string v0, "ScrollControl"

    return-object v0
.end method
