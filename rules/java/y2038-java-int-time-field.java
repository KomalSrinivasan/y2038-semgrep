class Session {
    // ruleid: y2038-java-int-time-field
    private int createdAt;
    // ruleid: y2038-java-int-time-field
    int expiresAt = 0;
    // ruleid: y2038-java-int-time-field
    public Integer lastLoginTs;
    // ruleid: y2038-java-int-time-field
    private int unixTimestamp;

    // ok: y2038-java-int-time-field
    private long updatedAt;
    // ok: y2038-java-int-time-field
    private int status;
    // ok: y2038-java-int-time-field
    private int retryCount;
    // ok: y2038-java-int-time-field
    private static final int DAYS_UNTIL_EXPIRATION = 4;
    // ok: y2038-java-int-time-field
    private int sessionTimeoutTs;
}
